# Security

This project is a monitoring and observability framework. It should not contain real credentials,
production IP addresses, or confidential firewall policies.

## Reporting issues

Open a private security advisory or contact the repository owner.

## Secrets handling

- Do not commit PRTG passhash/API tokens.
- Do not commit Elasticsearch credentials.
- Use environment variables, Ansible Vault, or a cloud secret manager.
- Use read-only accounts for monitoring integrations.
