DATAQUEST MYSQL ACADEMY V6

UPDATE / INSTALL
1. Extract this ZIP.
2. Upload ALL SIX files to the root of your existing GitHub repository, replacing files with the same names:
   - index.html
   - v5.js
   - manifest.webmanifest
   - sw.js
   - icon.svg
   - README.txt
3. Commit changes and wait for GitHub Pages to finish deploying.
4. Open the published app while online. If an installed app shows an old version, close it fully and reopen; on desktop use Ctrl+Shift+R.

WHAT'S NEW IN V6
- Built-in Supabase project URL and publishable key: no per-device credential setup.
- Account registration and sign-in. Use the SAME account on each of your devices; each friend should create a separate account.
- Automatic cloud sync after learning progress, interview attempts, drafts, bookmarks and XP are saved.
- Sync retries when the device comes back online; local progress remains available offline.
- Session refresh uses the Supabase refresh token; signing in is normally a one-time action per browser/device.
- Existing V4 lessons, SQL Lab, local database, 150 interview challenges and dashboard retained.

SUPABASE PROJECT
This build is configured for the Supabase project URL and publishable key supplied by the app owner. The publishable key is intended for browser clients. Do not add a secret/service_role key to this repository.
The dataquest_progress table and row-level security policy must already exist in the Supabase project. The setup SQL was run during the owner's setup; do not create duplicate policies. Email/password authentication must be enabled in Supabase Authentication settings. If email confirmation is enabled, confirm the signup email before signing in.

HOW TO USE
1. Open DataQuest and visit Dashboard.
2. Create your account or sign in.
3. On another device, open the same published URL and sign in with the SAME account.
4. Progress should load/merge and then sync automatically. Each friend uses a separate account.
5. A manual "Sync now" control remains available as a recovery/test action. Normal use does not require it.

SYNC NOTES
- Sync requires internet. Offline changes stay in that browser's local storage and are queued for retry when connectivity returns.
- On login, local and cloud progress are merged: completed lesson IDs and bookmarks are combined, XP keeps the higher value, and interview attempts preserve the highest try count and any correct/mastered result.
- Avoid actively editing the same account on several devices at exactly the same moment. Sync uses a read-merge-write cycle; it is suitable for personal learning progress but is not a transactional multi-user collaboration system.
- Browser storage is device/browser-specific. On a shared/public computer, sign out after use.
- Supabase free-tier limits and availability are controlled by Supabase.

DATABASE / DIALECT HONESTY
The embedded engine is SQL.js (SQLite compiled to WebAssembly), NOT a MySQL server. The learning material teaches MySQL concepts and includes a compatibility layer, but this is not full MySQL compatibility. Validate MySQL-specific behaviour on a real MySQL 8.x instance.

SECURITY
Only the public anon/publishable key is embedded in this browser app. NEVER place a Supabase secret/service_role key, database password or Supabase account password in GitHub. Row-level security must remain enabled on dataquest_progress. Keep your login password private.

LOCAL STORAGE
V4's local progress key and embedded database key are preserved. V5 interview attempts and bookmarks use their existing local key. Cloud sync stores learning progress, not the browser's SQL database file; every device loads the same built-in sample dataset.

EDUCATOR RESOURCES
The roadmap retains links to MySQL's official manual, SQLBolt, ThoughtSpot/Mode SQL Tutorial, Use The Index Luke and Dataquest's SQL guide. DataQuest explanations and interview questions are original learning notes/challenges.


V6.1 UPDATE
- Login/sign-up is now the first screen. The app content is hidden until sign-in.
- Lessons unlock in sequence. The next topic requires the previous topic challenge to pass.
- Completed topics can be reviewed; future topics display as locked.
