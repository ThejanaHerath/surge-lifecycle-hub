# Security requirements

- Enforce authentication and authorization at the server. Verify permissions on each protected action and restrict hire operations to permitted HR users.
- Validate input at the server and return errors that help the user correct input while protecting account and employee details.
- Protect employee and payroll data with explicit role and record access rules. Use synthetic fixtures for demos and capture evidence without sensitive values.
- Keep credentials and connector tokens outside version control. Use environment configuration and store only placeholder values in examples.
- Record relevant lifecycle and integration outcomes for audit. Protect audit records and exclude credentials and unnecessary personal details from logs.
- During release review, verify denied payroll access and review configuration, dependencies, and secret handling against the proposal's OWASP-guided security scope.
