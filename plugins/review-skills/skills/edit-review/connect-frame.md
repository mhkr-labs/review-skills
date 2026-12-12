# Connecting Frame.io (once per person)

Read this to the person step by step when they want Claude to open Frame links itself. It takes about two minutes. It uses Frame.io's own official connector and the team's Frame login.

## In Claude (claude.ai or the Claude desktop app)

1. Open **Customize**, then **Connectors**.
2. If **Frame.io** is listed under this plugin (Customize, Plugins, Review Skills, Connectors tab), click **Connect** there.
   Otherwise click **+**, choose **Add custom connector**, set the name to `Frame.io` and the URL to `https://mcp.frame.io/v1/mcp`, and click **Add**, then **Connect**.
3. An Adobe sign-in page opens. Sign in with the **team Frame login** (the same one you use on next.frame.io; ask the agency owner if you don't have it). If it emails a code, the agency owner can read it to you.
4. Click **Allow**.
5. Back in Claude, under the connector's tool permissions, set **Read-only tools** to **Always allow**. Leave **Interactive tools** on **Needs approval**.

## In Claude Code

The plugin adds the connector for you. Run `/mcp`, pick **frame-io**, choose **Authenticate**, and sign in with the team Frame login as above.

## If it doesn't work

- Signed in but Claude finds nothing: the sign-in probably picked a different Adobe account. Disconnect, then connect again and choose the team account.
- Can't sign in at all: skip the connector. Open the Frame link, click **Download** (720p is enough), and give Claude the file. The review works the same.
