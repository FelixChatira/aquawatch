# AquaWatch — Database Backup and Recovery

## 1. Overview

AquaWatch uses PostgreSQL for persistent storage of community water outage reports.

Database backups provide a way to recover application data if the database is lost, corrupted, or requires restoration.

This document describes the local PostgreSQL backup and recovery procedure tested with the AquaWatch Docker Compose environment.

## 2. Backup Strategy

The project uses PostgreSQL's `pg_dump` utility to create database backups.

Backups use PostgreSQL's custom archive format (`-Fc`).

This format supports selective restoration and inspection using `pg_restore`.

Backup files are stored in the local `backups/` directory.

The backup directory must not be committed to Git or included in the application Docker image.

## 3. Creating a Backup

Ensure the Docker Compose services are running.

Create the backup directory if it does not exist:

```bash
mkdir -p backups
```

Run:

```bash
docker compose exec -T db sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' > "backups/aquawatch_$(date +%F_%H%M%S).dump"
```

The command:

- Executes `pg_dump` inside the PostgreSQL container.
- Uses the configured PostgreSQL user and database.
- Creates a custom-format archive using `-Fc`.
- Redirects the resulting backup to the host's `backups/` directory.
- Includes a timestamp in the filename.

List the available backups:

```bash
ls -lh backups/
```

## 4. Verifying a Backup

A backup should be inspected before it is considered usable.

Use:

```bash
pg_restore --list backups/aquawatch_YYYY-MM-DD_HHMMSS.dump
```

Replace the filename with the actual backup filename.

The listing should show the archive contents, including database objects such as tables, data, sequences, and constraints.

A successful listing confirms that PostgreSQL can read the archive. It does not, by itself, prove that a complete restoration will succeed.

## 5. Testing Database Recovery

A restore test was performed using a separate temporary database.

This avoids overwriting the original application database during the test.

### 5.1 Create a Temporary Database

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d postgres -c "CREATE DATABASE aquawatch_restore_test;"'
```

### 5.2 Restore the Backup

Use the actual backup filename:

```bash
docker compose exec -T db sh -c 'pg_restore -U "$POSTGRES_USER" -d aquawatch_restore_test' < backups/aquawatch_YYYY-MM-DD_HHMMSS.dump
```

### 5.3 Verify the Restored Database

List its tables:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d aquawatch_restore_test -c "\dt"'
```

The expected result includes the `reports` table.

Inspect the restored records:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d aquawatch_restore_test -c "SELECT * FROM reports;"'
```

Compare the restored data with the original database.

A successful restore test demonstrates that the backup can be used to recreate the database objects and recover stored report data.

## 6. Cleaning Up the Restore Test

After verifying the restoration, remove the temporary database:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d postgres -c "DROP DATABASE aquawatch_restore_test;"'
```

This removes only the temporary test database, not the original AquaWatch database.

## 7. Recovery Considerations

Before restoring a backup into a production database:

1. Identify the correct backup file.
2. Inspect the archive with `pg_restore --list`.
3. Confirm the target database.
4. Preserve the existing database where possible before attempting recovery.
5. Restore the backup using an appropriate recovery procedure.
6. Verify the database tables and records.
7. Confirm that the application can connect and retrieve reports.

Restoring a backup over an existing database can replace or conflict with existing data. Restoration should therefore be planned carefully.

## 8. Operational Limitations

- A backup stored only on the same machine as the database may be lost if that machine or disk fails.
- Backups should be copied to a separate secure storage location as part of a production backup strategy.
- Backup frequency should reflect how much data the application can afford to lose.
- Backup retention should be defined to prevent unlimited storage growth.
- Database backup and recovery procedures should be tested periodically.

The restore procedure documented here was tested against the local Docker PostgreSQL database. Production Neon backup and recovery arrangements must be managed and verified separately.
