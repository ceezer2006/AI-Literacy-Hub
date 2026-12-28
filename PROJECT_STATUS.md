# Version 1 status

## Implemented
- Django + SQLite project structure and built-in authentication.
- Learner registration, login and logout.
- Five-course beginner pathway and server-side sequential unlocking.
- Lesson pages, knowledge checks and progress tracking.
- Final assessment workflow (70% pass mark), six starter Course 1 assessment questions, retakes and completion certificates.
- Django admin content management.
- Learner dashboard and progress chart.
- Starter curriculum seed command.

## Curriculum
- Course 1 uses the revised six-lesson outline.
- Course 2 has seven draft lessons; its outline still needs curriculum approval.
- Courses 3-5 are editable starter outlines and need full development and review.
- Seed-managed lesson content may be overwritten when the seed command is run again.

## Limitations before public release
- Course 1 has a small six-question final assessment bank and one-question lesson checks. Expand and review the question bank before public use; Courses 2-5 do not yet have final assessment banks.
- Public certificate verification is not implemented; certificate pages are private to the learner.
- Basic tests cover course unlocking and progress. Run `python manage.py test`; expand coverage, then complete accessibility review, hardened production settings, deployment configuration, backups and privacy documentation.
- Chart.js is loaded from a CDN, so the dashboard chart requires internet access.
- Video is intentionally deferred.
- Lesson text is original starter content; fact-check and expand it before publication. No third-party course text is copied.
