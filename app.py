# app.py
from microsoft_agents.hosting.core import (
   AgentApplication,
   TurnState,
   TurnContext,
   MemoryStorage,
   AgentAuthConfiguration,
)
from microsoft_agents.hosting.aiohttp import CloudAdapter
from main import start_server

AGENT_APP = AgentApplication[TurnState](
    storage=MemoryStorage(), adapter=CloudAdapter()
)

async def _help(context: TurnContext, _: TurnState):
    await context.send_activity(
        "Welcome to the Echo Agent sample 🚀. "
        "Type /help for help or send a message to see the echo feature in action."
    )

AGENT_APP.conversation_update("membersAdded")(_help)

AGENT_APP.message("/help")(_help)


@AGENT_APP.activity("message")
async def on_message(context: TurnContext, _):
    await context.send_activity(f"you said: {context.activity.text}")

import os

if __name__ == "__main__":
    try:
        # Load Microsoft App Registration details for production authentication
        client_id = os.environ.get("CONNECTIONS__SERVICE_CONNECTION__SETTINGS__CLIENTID") or os.environ.get("MicrosoftAppId") or os.environ.get("MICROSOFT_APP_ID")
        client_secret = os.environ.get("CONNECTIONS__SERVICE_CONNECTION__SETTINGS__CLIENTSECRET") or os.environ.get("MicrosoftAppPassword") or os.environ.get("MICROSOFT_APP_PASSWORD")
        tenant_id = os.environ.get("CONNECTIONS__SERVICE_CONNECTION__SETTINGS__TENANTID") or os.environ.get("MicrosoftAppTenantId") or os.environ.get("MICROSOFT_APP_TENANT_ID")

        if client_id and client_secret:
            auth_config = AgentAuthConfiguration(
                client_id=client_id,
                client_secret=client_secret,
                tenant_id=tenant_id
            )
        else:
            # Fallback to anonymous allowed for local testing/playground
            auth_config = AgentAuthConfiguration(anonymous_allowed=True)

        start_server(AGENT_APP, auth_config)
    except Exception as error:
        raise error