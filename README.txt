DATAQUEST MYSQL ACADEMY V6

UPDATE / INSTALL
1. Extract this ZIP.
2. Upload ALL SIX files to the root of your existing GitHub repository, replacing files with the same names.
   - index.html
   - v6.js
   - manifest.webmanifest
   - sw.js
   - icon.svg
   - README.txt
3. Commit changes and wait for GitHub Pages to finish deploying.
4. Open the published app while online. If the installed app shows an old version, close it fully and reopen; on desktop use Ctrl+Shift+R.

WHAT'S NEW IN V6
- 150 interview-style SQL challenges: 50 Beginner, 50 Intermediate and 50 Advanced.
- Topic filters, attempts, saved drafts, bookmarks, hidden reference solutions, result comparison and 10 XP for each question's first correct solution.
- Personalised dashboard: questions attempted/mastered, accuracy, difficulty-wise progress and topics to revisit.
- Optional cross-device account sync using a Supabase project owned/configured by the user. Existing local progress remains available without an account.
- Existing V4 theory lessons, local SQL Lab and sample database retained.

DATABASE / DIALECT HONESTY
The embedded engine is SQL.js (SQLite compiled to WebAssembly), NOT a MySQL server. V4's MySQL compatibility functions remain. The interview bank focuses on MySQL concepts and uses compatible query forms where practical, but some advanced SQLite engine syntax is used to make the local exercises executable. MySQL-specific features such as stored procedures, InnoDB locks, full EXPLAIN behaviour, optimizer details and some date/window semantics must be validated on a real MySQL 8.x instance. Do not interpret the embedded engine as full MySQL compatibility.

OPTIONAL CLOUD SYNC SETUP
1. Create a Supabase project and enable email/password authentication.
2. In Supabase SQL Editor, run:

create table if not exists public.dataquest_progress (
  user_id uuid primary key references auth.users(id) on delete cascade,
  progress jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.dataquest_progress enable row level security;
create policy "Users manage own progress" on public.dataquest_progress
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

3. In DataQuest Dashboard, enter your Supabase project URL and public anon/publishable key, then save.
4. Create an account or sign in. Use Upload progress on the source device, then sign in on another device and choose Restore cloud progress.
5. Each learner should use their own account. Cloud sync is manual (upload/restore), requires internet, and is optional. Supabase free-tier limits and availability are controlled by Supabase.

SECURITY
Only use the public anon/publishable key in this browser app. NEVER place a Supabase service-role/secret key in GitHub. Row-level security ensures each signed-in user can access only their own progress. Keep your account password private.

LOCAL STORAGE
V4's local progress key and embedded database key are preserved. V6 question attempts and bookmarks use a separate local key. Restoring cloud progress replaces the local progress on that device after confirmation. Cloud sync stores learning progress, not the browser's SQL database file; every device loads the same built-in sample dataset.

EDUCATOR RESOURCES
The V4 roadmap retains links to MySQL's official manual, SQLBolt, ThoughtSpot/Mode SQL Tutorial, Use The Index Luke and Dataquest's SQL guide. DataQuest explanations and interview questions are original summaries/challenges, not copied course transcripts.

V6 notes: Supabase login is mandatory. Credentials use the project URL and public publishable key in v6.js. Never add a service-role/secret key. Lesson topics unlock in sequence after a correct SQL challenge. Progress and interview practice sync automatically after changes and when connectivity returns.

V6.1 HOTFIX: Defines the original V5 practice-storage key (dataquest-v5-practice-v1) used when loading interview attempts and bookmarks. Replace v6.js with this package's v6.js (or upload the complete package).
