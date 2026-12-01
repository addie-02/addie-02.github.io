# Instagram feed setup

The Social Media page (`/posts/`) shows the latest posts from **@behindtheresearch** and
**@phdyourway** without any third-party widget, ads or tracking:

- **`.github/workflows/instagram-sync.yml`** runs daily. It asks Instagram's official API for
  the newest 12 posts of each account, saves resized images to `images/instagram/<account>/`
  and a list of posts to `_data/instagram/<account>.json`, then commits them.
- **`.github/workflows/instagram-token-refresh.yml`** runs weekly. Instagram tokens expire
  after 60 days; this renews them and saves the new ones back into GitHub, so you only do
  the setup below once.
- **`_includes/instagram-grid.html`** draws the grid. Until an account has been set up, the
  page shows a "Posts will appear here soon" message with a link to that profile.

You can set the accounts up one at a time: an account with no token is simply skipped.

---

## Step 1 – Make each Instagram account a professional account

The API only works for **Creator** or **Business** accounts (free, reversible, and your
posts and followers are unaffected). For each of the two accounts, in the Instagram app:

1. Profile → **☰ menu** → **Settings and activity** → **Account type and tools**.
2. **Switch to professional account** → choose **Creator** (or Business) → pick any category.

## Step 2 – Create a Meta developer app (once, for both accounts)

1. Go to <https://developers.facebook.com>, log in with Facebook, and click **Get started**
   to register as a developer if you haven't already.
2. **My Apps** → **Create app**.
3. App name: anything, e.g. `addie-website-feed`. Enter your email.
4. Use case: **Manage messaging & content on Instagram** → **Next**.
5. Business portfolio: **I don't want to connect a business portfolio yet** → **Next** →
   **Create app**.

The app can stay in **Development** mode forever – no App Review or business verification
is needed, because it only reads your own accounts.

## Step 3 – Allow the app to read both accounts

1. In the app dashboard: **App roles** → **Roles** → **Add People** → **Instagram Tester**.
2. Enter `behindtheresearch` → **Add**. Repeat for `phdyourway`.
3. Accept each invite: log in to <https://www.instagram.com> as that account, go to
   <https://www.instagram.com/accounts/manage_access/> → **Tester invites** → **Accept**.
   (Log out and repeat for the other account.)

## Step 4 – Generate an access token

In the app dashboard: **Use cases** → **Customize** next to
*Manage messaging & content on Instagram*. The left-hand menu shows one of two setups,
depending on how Meta created your app. Follow whichever matches; the workflows accept
either kind of token.

### 4A – You see "API setup with Unified login" (most new apps)

1. Click **API setup with Unified login**.
2. Under **Configure your app**, click **Create new configuration**:
   - Name: e.g. `website-feed`.
   - Token expiration: choose **Never** (if offered).
   - Permissions: click **Edit permissions** and keep only **instagram_basic** (read profile
     and media). Untick messaging, comments, content publishing and ads – the website only
     reads posts, and a narrower token is safer if it ever leaks.
   - If asked for assets/accounts, select **both** Instagram accounts.
   - Click **Use this configuration**.
3. If it asks for a **Redirect URL**, enter `https://addie-02.github.io/` and **Save**.
   Nothing is ever sent there for this feed; Meta just requires a value. You can ignore
   the **Webhooks** section – the feed doesn't use it.
4. Under **Generate access tokens**, click **Add account**, log in as `behindtheresearch`,
   approve, then click **Generate token**. **Copy it straight away – Meta only shows it
   once.** It starts with `EAA`.
5. Repeat for `phdyourway`. (If one token already lists both accounts, you can use the
   same token for both secrets in Step 5.)

You can **skip Step 6** with these tokens: they don't expire, so they never need refreshing.
If the configuration didn't offer "Never", note the expiry date and generate a new token
before then.

### 4B – You see "API setup with Instagram login"

1. Click **API setup with Instagram login**.
2. Under **Generate access tokens**, click **Add account**, log in as `behindtheresearch`,
   and approve.
3. Click **Generate token** next to that account and copy the token (it starts with `IG`).
   Keep it private – it gives read access to the account.
4. Repeat for `phdyourway` (log out of Instagram in the browser first if it signs you
   straight back into the first account).

These tokens expire after 60 days, so **do Step 6** so they renew automatically.

## Step 5 – Store the tokens in GitHub

On GitHub, open the repository **addie-02/addie-02.github.io** → **Settings** →
**Secrets and variables** → **Actions** → **New repository secret**, and add:

| Name | Value |
| --- | --- |
| `INSTAGRAM_TOKEN_BEHINDTHERESEARCH` | token for @behindtheresearch |
| `INSTAGRAM_TOKEN_PHDYOURWAY` | token for @phdyourway |

Names must match exactly (capitals and underscores).

## Step 6 – Let the refresh workflow update the tokens (Instagram-login tokens only)

Skip this step if you used **4A** (Unified login). For **4B** tokens: GitHub's built-in workflow token isn't allowed to change secrets, so the weekly refresh
needs a personal access token limited to this one repository:

1. GitHub → your profile picture → **Settings** → **Developer settings** →
   **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. Name: `instagram-token-refresh`. Expiration: **1 year** (set a calendar reminder).
3. Repository access: **Only select repositories** → `addie-02/addie-02.github.io`.
4. Permissions → **Repository permissions** → **Secrets**: **Read and write**.
   Leave everything else as *No access*.
5. **Generate token**, copy it, and add it as another repository secret named
   **`SECRETS_ADMIN_PAT`** (same place as Step 5).

## Step 7 – Push and run it the first time

1. Push this code to GitHub (`git push`).
2. On GitHub open the **Actions** tab. If asked, click **I understand my workflows, go ahead
   and enable them**.
3. Select **Sync Instagram feeds** → **Run workflow** → **Run workflow**.
4. After about a minute it should go green, and a commit called **Update Instagram feeds**
   appears. GitHub Pages republishes the site a few minutes later.
5. **4B tokens only:** the next day (tokens must be at least 24 hours old), run
   **Refresh Instagram tokens** once by hand to check it works. (With 4A tokens it just
   reports "no refresh needed".) After that both workflows run on their own.

Because the sync workflow commits to the repo, run `git pull` before you start editing
locally, so your copy has the latest feed.

---

## Troubleshooting

Open the failed run in the **Actions** tab and look at the red step.

| Message | What to do |
| --- | --- |
| `No token set for … skipping` | That secret is missing or misnamed (Step 5). |
| `This token can't see @… (accounts it can see: …)` | 4A token: edit the configuration to include that Instagram account, generate a new token, and update the secret. |
| `10 OAuthException` / permission errors | The token lacks **instagram_basic** – edit the configuration's permissions and generate a new token. |
| `190 OAuthException … expired` / `Session has expired` | The token lapsed (e.g. refresh never ran). Generate a new one (Step 4) and replace the secret. |
| `API access blocked` / checkpoint errors | Instagram wants a security check. Log in to that account in the app, complete any prompts, then re-run. |
| `SECRETS_ADMIN_PAT is not set` / `HTTP 403` from `gh secret set` | Create or renew the personal access token (Step 6). |
| Run succeeded but the site didn't change | Check **Settings → Pages** still publishes from `master`, or push any small change to trigger a rebuild. |

To change how many posts appear, edit `limit=9` in `_pages/posts.md` (up to 12, or raise
`--count` in `instagram-sync.yml`).
