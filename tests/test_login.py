import os
from io import StringIO
from secrets import token_urlsafe
from unittest.mock import patch

from django.conf import settings
from django.contrib.auth.models import Group
from django.contrib.sessions.models import Session
from django.core.management import call_command
from django.test import Client, TestCase

from access.models import User
from access.roles import Role, assigned_role


class LoginAcceptanceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.password = token_urlsafe()
        cls.hr_group = Group.objects.create(name=Role.HR)
        cls.employee_group = Group.objects.create(name=Role.EMPLOYEE)
        cls.hr = User.objects.create_user("hr@surge.example", cls.password)
        cls.employee = User.objects.create_user("employee@surge.example", cls.password)
        cls.hr.groups.add(cls.hr_group)
        cls.employee.groups.add(cls.employee_group)

    def setUp(self):
        self.client = Client(enforce_csrf_checks=True)

    def post_with_csrf(self, path, data=None):
        csrf_token = self.client.cookies[settings.CSRF_COOKIE_NAME].value
        return self.client.post(path, data or {}, headers={"X-CSRFToken": csrf_token})

    def sign_in(self, user):
        self.client.get("/login")
        response = self.post_with_csrf("/login", {"username": user.email, "password": self.password})
        self.assertRedirects(response, "/hub", fetch_redirect_response=False)

    def assert_no_session(self):
        self.assertNotIn(settings.SESSION_COOKIE_NAME, self.client.cookies)
        self.assertFalse(Session.objects.exists())

    def test_hr_signs_in_after_protected_page_redirect(self):
        self.assertRedirects(self.client.get("/hub/hires/new"), "/login")
        response = self.post_with_csrf(
            "/login?next=/hub/hires/new",
            {"username": self.hr.email.upper(), "password": self.password},
        )
        self.assertRedirects(response, "/hub", fetch_redirect_response=False)
        landing = self.client.get("/hub")
        self.assertEqual(landing.context["role"], Role.HR)
        self.assertContains(landing, 'href="/hub/hires/new"')
        self.assertRedirects(self.client.get("/login"), "/hub")

    def test_employee_has_hub_access_and_no_hire_navigation(self):
        self.sign_in(self.employee)
        landing = self.client.get("/hub")
        self.assertEqual(landing.context["role"], Role.EMPLOYEE)
        self.assertNotContains(landing, 'href="/hub/hires/new"')
        self.assertRedirects(self.client.get("/login"), "/hub")

    def test_missing_and_malformed_fields_receive_field_feedback(self):
        self.client.get("/login")
        for data, field, code in (
            ({"password": self.password}, "username", "required"),
            ({"username": self.hr.email}, "password", "required"),
            ({"username": "malformed", "password": self.password}, "username", "invalid"),
        ):
            with self.subTest(field=field, code=code):
                response = self.post_with_csrf("/login", data)
                self.assertEqual(response.context["form"].errors.as_data()[field][0].code, code)
                self.assert_no_session()

    def test_unknown_email_and_wrong_password_return_same_generic_error(self):
        self.client.get("/login")
        for email, password in (
            ("unknown@surge.example", self.password),
            (self.hr.email, token_urlsafe()),
        ):
            with self.subTest(case="unknown email" if email != self.hr.email else "wrong password"):
                response = self.post_with_csrf("/login", {"username": email, "password": password})
                self.assertEqual(list(response.context["form"].non_field_errors()), [
                    "The work email or password is incorrect.",
                ])
                self.assert_no_session()

    def test_signed_out_pages_redirect_and_submission_is_unauthorized(self):
        self.assertRedirects(self.client.get("/hub"), "/login")
        self.assertRedirects(self.client.get("/hub/hires/new"), "/login")
        response = self.client.post("/api/hires")
        self.assertEqual(response.status_code, 401)
        self.assert_no_session()

    def test_employee_is_denied_at_both_hire_routes(self):
        self.sign_in(self.employee)
        self.assertEqual(self.client.get("/hub/hires/new").status_code, 403)
        response = self.client.post("/api/hires")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json()["error"], "This action requires the HR role.")

    def test_hr_reaches_validation_after_csrf_check(self):
        self.sign_in(self.hr)
        hire_page = self.client.get("/hub/hires/new")
        self.assertContains(hire_page, 'action="/api/hires"')
        self.assertEqual(self.client.post("/api/hires").status_code, 403)
        response = self.post_with_csrf("/api/hires")
        self.assertEqual(response.status_code, 400)
        self.assertIn("name", response.context["form"].errors)

    def test_credentials_for_account_without_a_recognized_role_are_denied(self):
        user = User.objects.create_user("unassigned@surge.example", self.password)
        self.client.get("/login")
        response = self.post_with_csrf("/login", {"username": user.email, "password": self.password})
        self.assertEqual(response.status_code, 200)
        self.assert_no_session()

    def test_removed_role_loses_access_on_next_request(self):
        self.sign_in(self.hr)
        self.hr.groups.clear()
        self.assertEqual(self.client.get("/hub").status_code, 403)
        self.assertEqual(self.client.get("/hub/hires/new").status_code, 403)
        self.assertEqual(self.client.post("/api/hires").status_code, 403)

    def test_sign_out_ends_database_session_and_requires_fresh_login(self):
        self.sign_in(self.hr)
        session_key = self.client.cookies[settings.SESSION_COOKIE_NAME].value
        self.assertTrue(Session.objects.filter(session_key=session_key).exists())
        self.assertEqual(self.client.get("/logout").status_code, 405)
        self.assertEqual(self.client.post("/logout").status_code, 403)
        self.assertRedirects(self.post_with_csrf("/logout"), "/login")
        self.assertFalse(Session.objects.filter(session_key=session_key).exists())
        self.assertRedirects(self.client.get("/hub"), "/login")
        self.assertEqual(self.client.post("/api/hires").status_code, 401)


class SeedLoginTestUsersTests(TestCase):
    def test_seed_command_can_be_rerun_and_assigns_distinct_roles(self):
        hr_password = token_urlsafe()
        employee_password = token_urlsafe()
        with patch.dict(os.environ, {
            "SURGE_HR_TEST_PASSWORD": hr_password,
            "SURGE_EMPLOYEE_TEST_PASSWORD": employee_password,
        }):
            for _ in range(2):
                call_command("seed_login_test_users", stdout=StringIO())

        self.assertEqual(User.objects.count(), 2)
        hr = User.objects.get(email="hr@surge.example")
        employee = User.objects.get(email="employee@surge.example")
        self.assertTrue(hr.check_password(hr_password))
        self.assertTrue(employee.check_password(employee_password))
        self.assertEqual(assigned_role(hr), Role.HR)
        self.assertEqual(assigned_role(employee), Role.EMPLOYEE)
