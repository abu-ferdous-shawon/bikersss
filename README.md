### bikeparts

Bike Parts & Accessories Shop runs inside ERPNext Desk. Start with the [M1–M6 functionality reference](docs/functionality.md) for scope and role access, or open the [shop user manual](docs/user_manual.md) for instructions from first sign-in through drawer closing and reporting.

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench install-app bikeparts
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/bikeparts
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit
