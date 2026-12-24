# Documentation Synchronisation

## 1. Purpose

I developed this documentation-as-code system to maintain consistent technical documentation across CloudOps ServiceDesk.

The system combines verified project metadata, repository source inspection, controlled Markdown generation, evidence registration, revision maintenance and automated regression testing.

## 2. Architecture

| Component | Responsibility |
| --- | --- |
| metadata.py | Central metadata loading and validation |
| inventory.py | Repository source inspection |
| validators.py | Metadata, evidence and target validation |
| generators.py | Technical Markdown generation |
| reconciliation.py | Controlled status and revision maintenance |
| sync_docs.py | Documentation synchronisation |
| delivery_scope.py | Controlled application delivery detection |
| pre_commit.py | Automatic pre-commit synchronisation and validation |
| install_hook.py | Safe local Git hook installation |
| hooks/pre-commit | Git hook launcher |
| tests/ | Automated regression tests |

## 3. Central Metadata

The metadata registries are located in docs/metadata/.

- project.json: Verified milestones and outstanding activities.
- evidence.json: Numbered technical evidence and references.
- targets.json: Documentation generation and reconciliation rules.

I only record milestone acceptance following implementation and validation.

## 4. Usage

Execute the following commands from the repository root.

### Preview proposed changes

    python scripts/documentation/sync_docs.py

### Review proposed changes

    python scripts/documentation/sync_docs.py --diff

### Apply validated changes

    python scripts/documentation/sync_docs.py --apply

### Check documentation consistency

    python scripts/documentation/sync_docs.py --check

### Synchronise an individual document

    python scripts/documentation/sync_docs.py --target README.md --apply

### Exit Codes

| Exit code | Meaning |
| --- | --- |
| 0 | Successful execution |
| 1 | Documentation requires synchronisation |
| 2 | Operational or validation error |

### Automatic Git Integration

Install the local pre-commit hook:

    python scripts/documentation/install_hook.py

The hook automatically checks documentation before each normal Git commit.

If generated documentation is outdated, the hook applies the validated updates and pauses the commit so I can review and stage them.

The hook does not automatically stage files or create commits. Unstaged and untracked changes require review before synchronisation.

The hook must be installed locally after cloning the repository.

### Continuous Integration

The dedicated documentation workflow runs regression tests and validates documentation consistency on main branch pushes, pull requests and manual execution.

The application delivery pipeline uses change-scope detection to avoid unnecessary image publication for documentation-only updates.

Application testing remains independent of documentation validation.

## 5. Automated Testing

    python -m unittest discover -s scripts/documentation/tests -p "test_*.py" -v

The regression tests validate metadata protection, sensitive path exclusion, source encoding compatibility, historical content preservation, revision maintenance, idempotency, evidence numbering, link validation and failure recovery.

The tests use Python's standard library and do not require application services or AWS connectivity.

## 6. Development Workflow

After completing an engineering milestone:

1. Validate the implementation.
2. Update verified project metadata.
3. Register relevant technical evidence.
4. Preview documentation changes.
5. Apply validated synchronisation.
6. Run automated tests.
7. Verify documentation consistency.
8. Review, commit and push the verified changes.

## 7. Safety and Recovery

The synchronisation engine creates backups before applying documentation changes.

I protect historical engineering information using controlled generation boundaries and explicit reconciliation rules.

The automation does not automatically commit changes, provision AWS infrastructure or declare unverified milestones completed.

Sensitive environment files, Terraform state files, local logs and Python caches are excluded from repository source inspection.

Evidence must be manually reviewed for confidential information before publication.

## 8. Maintenance Boundaries

Generated sections are maintained from metadata and supported repository source declarations.

Manually authored technical explanations remain subject to engineering review.

New document types, source formats and generation requirements may require extensions to the automation.

Terraform resource declarations do not establish the current operational state of deployed infrastructure.

## 9. Related Documentation

- [Project Overview](../../docs/readme/01-Project-Overview.md)
- [Project Structure](../../docs/readme/04-Project-Structure.md)
- [DevOps](../../docs/readme/10-DevOps.md)
- [Project Status](../../docs/readme/15-Project-Status.md)
- [Roadmap](../../docs/readme/16-Roadmap.md)
- [Technical Evidence](../../docs/readme/19-Screenshots.md)

## 10. Document Status

Actively maintained.
