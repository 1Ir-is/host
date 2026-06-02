import os
import time

from pyngrok import conf, ngrok

NGROK_TOKEN = "3DifowybMk418UxiuLKfUHxpInt_7hqmihaCCBAxxPj9GotcY"


def main() -> None:
    port = int(os.getenv("PORT", "3001"))
    region = os.getenv("NGROK_REGION", "ap")
    try:
        # Stop stale ngrok agent process to avoid "endpoint already online" errors.
        ngrok.kill()

        ngrok.set_auth_token(NGROK_TOKEN)
        pyngrok_config = conf.PyngrokConfig(region=region)
        public_url = ngrok.connect(port, pyngrok_config=pyngrok_config).public_url
    except Exception as error:
        print("Failed to start ngrok tunnel.")
        print(f"Details: {error}")
        print("Check your hardcoded ngrok token or ngrok.yml token in dashboard.ngrok.com.")
        print(f"Also verify your local service is running on localhost:{port}.")
        return

    print("=" * 50)
    print(f"Tunnel target: localhost:{port}")
    print(f"Ngrok region: {region}")
    print(f"FRONTEND URL FOR CLIENT: {public_url}")
    print(f"API DOCS (if available): {public_url}/docs")
    print("Press Ctrl+C to stop.")
    print("=" * 50)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down ngrok tunnel...")
        ngrok.kill()


if __name__ == "__main__":
    main()