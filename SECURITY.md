# Local database credentials

The application reads database settings from environment variables. Do not put
real credentials in Python files, commit them to Git, or paste them into issues.

## Configure the local environment (Ubuntu / WSL)

1. Rotate the MySQL password for the database user if it has ever been committed
   to a public repository.
2. Copy the example file:

   ```bash
   cp .env.example .env
   nano .env
   ```

3. Replace the placeholders in `.env` with your new local MySQL credentials.
4. Load the values into the current shell before running the app or tests:

   ```bash
   set -a
   source .env
   set +a
   ```

5. Start the application or run tests from that same shell.

The real `.env` file is ignored by Git. Only `.env.example`, which contains
placeholders, should be committed.

## Important: previously exposed credentials

Moving the password out of source code does not invalidate a password that was
already exposed. Change the MySQL user's password separately. Also remember
that old Git commits may still contain the previous credential; after rotating
it, review repository history and arrange a history cleanup if needed. Do not
rewrite shared history without coordinating with collaborators.
