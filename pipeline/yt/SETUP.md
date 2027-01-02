# Connect YouTube (once, about 30 minutes)

Use a browser, best on a computer. Never paste any of these values into a chat or a file.

**1. Google project**
1. Open https://console.cloud.google.com, sign in, create a project called `micro-build`.
2. *APIs & Services > Library*: enable **YouTube Data API v3** and **Google Drive API**.

**2. Consent screen** (*APIs & Services > OAuth consent screen*, also called *Google Auth Platform*)
1. App name `Micro Build uploader`, your email twice, audience **External**.
2. *Audience > Publish app*, so the status is **In production**. If it stays on "Testing", access stops after 7 days. No Google review is needed for your own use.

**3. Client** (*Clients > Create client*)
1. Type **Web application**. Under *Authorized redirect URIs* add exactly `https://developers.google.com/oauthplayground`
2. Keep the **client ID** and **client secret** open.

**4. Permission key**
1. Open https://developers.google.com/oauthplayground. Gear icon: tick **Use your own OAuth credentials**, fill in the ID and secret. Access type **Offline**.
2. In *Input your own scopes* paste (one line, one space between):
   `https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/drive.readonly`
3. **Authorize APIs**, choose the account that owns **@seennema7732**. On "Google hasn't verified this app": *Advanced > Go to Micro Build uploader*. It is your own app. Tick both boxes.
4. **Exchange authorization code for tokens**, copy the **Refresh token** (starts with `1//`).

If the channel's account cannot open the Drive folder: share the folder with that account (Viewer), or repeat step 4 with the Drive account and keep that second key as `DRIVE_REFRESH_TOKEN`.

**5. Store them on GitHub** (repository *Settings > Secrets and variables > Actions > New repository secret*)

| Name | Value |
|---|---|
| `YT_CLIENT_ID` | client ID |
| `YT_CLIENT_SECRET` | client secret |
| `YT_REFRESH_TOKEN` | refresh token |
| `DRIVE_REFRESH_TOKEN` | only if needed, see step 4 |

**6. Test**: *Actions > YouTube > Run workflow > check*. It posts nothing. The log should name your channel and say `next: upload 1`.

## Running it
- Settings: `config.toml`. `mode = "trial"`: Eps 1-3 go up private, then it waits. `mode = "live"`: makes those three public one by one, then posts new episodes publicly.
- Two runs a day, one episode each. GitHub can start a run some minutes late. If Google fails, nothing is posted and the next run tries the same episode again.
- Only files byte-identical to an approved version (`approved.json`) are posted; a full-size (~20 MB) file in the folder is preferred over the small one.
- Stop: *Actions > YouTube > ... > Disable workflow*. Take back all access: https://myaccount.google.com/permissions
- GitHub pauses schedules in public repositories after 60 days without a commit; it emails first, and one click turns it back on.
