import dotenv from 'dotenv';

dotenv.config();

export const config = {
  serverName: 'BYOA Greeting MCP',
  serverVersion: '1.0.0',
  port: process.env.PORT || Number(3002),
  skEnvUrl: process.env.SCALEKIT_ENVIRONMENT_URL || '',
  skClientId: process.env.SCALEKIT_CLIENT_ID || '',
  skClientSecret: process.env.SCALEKIT_CLIENT_SECRET || '',
  skConnectionId: process.env.SCALEKIT_CONNECTION_ID || '',
  logLevel: 'info',
  mcpServerId: process.env.MCP_SERVER_ID || '',
  protectedResourceMetadata: process.env.PROTECTED_RESOURCE_METADATA || '',
  expectedAudience: process.env.EXPECTED_AUDIENCE || '',
};
