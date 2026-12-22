# Greeting MCP Server

A secure Model Context Protocol (MCP) server for greeting users. This project demonstrates secure, permissioned mcp with dynamic client registration using Scalekit's platform.

## Prerequisites
- Node.js (v18+ recommended)
- npm
- Access to [app.scalekit.com](https://app.scalekit.com) with workspace
- (Optional) VS Code Insider with MCP extension, or any compatible MCP client

## Getting Started

### 1. Enable Full Stack Authentication
- Go to [app.scalekit.com](https://app.scalekit.com) and log in to your workspace.
- Enable **Full Stack Authentication** for your workspace.

### 2. Obtain Credentials
- Copy your **Environment URL**, **Client ID**, and **Client Secret** from the Settings -> API Credentials section on Scalekit dashboard.

### 3. Configure Environment Variables
- Create or update a `.env` file in the root of the `greeting-mcp-node` directory.
- Add the following variables:
	```env
	PORT=3002 # (Optional) Port to run the server on. Defaults to 3002 if not set.
	SCALEKIT_ENVIRONMENT_URL=your_environment_url
	SCALEKIT_CLIENT_ID=your_client_id
	SCALEKIT_CLIENT_SECRET=your_client_secret
	# Add MCP_SERVER_ID and PROTECTED_RESOURCE_METADATA in later steps
	# Add EXPECTED_AUDIENCE in later steps
	```

	- `PORT`: (optional) The port the server will listen on. Defaults to 3002.
	- `EXPECTED_AUDIENCE`: (required for some deployments) Should match the MCP server URL as registered in the Scalekit dashboard (e.g., `http://localhost:3002/`).

### 4. Set Up Permissions
- In [app.scalekit.com](https://app.scalekit.com), navigate to **Authorization** > **Permissions**.
- Create a permission:
	- **Name:** `usr:read`
	- **Description:** `Reading basic information of the users`


### 5. Register the MCP Server
- Go to **MCP Servers** in [app.scalekit.com](https://app.scalekit.com).
- Register a new MCP server:
	- **Server Identifier:** `http://localhost:3002/` (ensure a trailing slash)
- After creation, copy:
	- **MCP Server ID** (looks like `res_XXX`)
	- **Protected Resource Metadata** (as JSON)
- Add these to your `.env` file. **Minify** the JSON for `PROTECTED_RESOURCE_METADATA` (remove all whitespace):
	```env
	MCP_SERVER_ID=res_XXX
	PROTECTED_RESOURCE_METADATA='{...minified_json...}'
	EXPECTED_AUDIENCE='http://localhost:3002/'
	```


### 6. Install Dependencies and Build
```sh
npm install
npm run build
```


### 7. Run the Server
```sh
npm run start
```

The server will start on `http://localhost:3002` (or the port you set in `.env`).

### 8. Connect with an MCP Client
- Use an MCP client (e.g., VS Code Insider with MCP extension).
- Open your `mcp.json` and paste:
	```json
	{
		"servers": {
			"greeting": {
				"url": "http://localhost:3002/",
				"type": "http"
			}
		},
		"inputs": []
	}
	```
- Click **Start**.

### 9. Authorize and Test
- Allow all prompts in the MCP client.
- Log in with your email address and authorize when prompted.
- In your MCP client, enter a prompt like:
	> Can you please greet John?
- You should see the greeting tool being invoked (allow if prompted).

#### Note - For Non-OAuth MCP Clients
If your MCP client does not support OAuth, use the following in your `mcp.json`. This makes use of mcp-remote to handle authentication:
```json
{
	"servers": {
		"greet": {
			"url": "http://localhost:3002/",
			"type": "http"
		}
	}
}

```

---

## License
See [LICENSE](./LICENSE).

---

For more information, visit [Scalekit Documentation](https://docs.scalekit.com/authenticate/mcp/intro-to-mcp-auth/) or contact your workspace admin.