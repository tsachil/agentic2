import time
from playwright.sync_api import sync_playwright, expect

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        dummy_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0dXNlciIsImV4cCI6MTkwMDAwMDAwMH0.signature"

        # Mock API responses
        # 1. Mock Agent
        page.route("**/agents/1", lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body='{"id": "1", "name": "Test Agent", "description": "Testing", "purpose": "To test the chat input", "status": "active", "tools": []}'
        ))

        # 2. Mock Sessions
        page.route("**/agents/1/sessions", lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body='[{"id": "session1", "agent_id": "1", "name": "Test Session", "created_at": "2023-01-01T00:00:00"}]'
        ))

        # 3. Mock Session History
        page.route("**/agents/sessions/session1/history", lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body='[]'
        ))

        # 4. Mock Execute Chat
        page.route("**/agents/sessions/session1/execute", lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body='{"response": "Response from bot", "tool_calls": []}'
        ))

        # 5. Mock User Profile (fetched on login/mount)
        page.route("**/users/me", lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body='{"id": 1, "email": "test@example.com", "full_name": "Test User", "role": "user"}'
        ))

        # Navigate to login first to set token
        print("Navigating to login page...")
        page.goto("http://localhost:5173/login")

        # Inject token
        print("Injecting token...")
        page.evaluate(f"window.localStorage.setItem('token', '{dummy_token}')")

        # Navigate to chat
        print("Navigating to chat page...")
        page.goto("http://localhost:5173/agent/1/chat")

        # Wait for the input to be visible
        input_selector = "textarea[placeholder='Type a message...']"
        print("Waiting for input selector...")
        try:
            page.wait_for_selector(input_selector, timeout=5000)
        except Exception as e:
            print("Failed to find input selector. Current URL:", page.url)
            page.screenshot(path="verification/failure_selector.png")
            browser.close()
            return

        # Focus and Type
        print("Typing message...")
        page.click(input_selector)
        page.keyboard.type("Hello")
        page.keyboard.press("Shift+Enter")
        page.keyboard.type("World")

        # Verify content
        input_value = page.input_value(input_selector)
        if "Hello\nWorld" not in input_value:
            print(f"FAILED: Expected newline in input, got: {repr(input_value)}")
            page.screenshot(path="verification/failure_newline.png")
            browser.close()
            return

        print("SUCCESS: Shift+Enter created a newline.")

        # Verify Send Button accessibility
        send_button = page.locator("button[aria-label='Send message']")
        if not send_button.is_visible():
             print("FAILED: Send button with aria-label 'Send message' not found.")
             # Check if there is any button
             buttons = page.locator("button").all()
             print(f"Found {len(buttons)} buttons.")
             page.screenshot(path="verification/failure_aria.png")
             browser.close()
             return

        print("SUCCESS: Send button has aria-label.")

        # Take screenshot of the state before sending
        page.screenshot(path="verification/chat_input_multiline.png")
        print("Screenshot taken: verification/chat_input_multiline.png")

        # Send
        print("Sending message...")
        page.keyboard.press("Enter")

        # Verify input cleared
        expect(page.locator(input_selector)).to_be_empty()
        print("SUCCESS: Enter sent the message and cleared input.")

        # Verify message added to list (optimistic update)
        print("Checking for message in chat...")
        try:
            expect(page.get_by_text("Hello\nWorld")).to_be_visible(timeout=5000)
            print("SUCCESS: Message appeared in chat with newline preserved.")
        except:
             print("FAILED: Message not found in chat.")
             page.screenshot(path="verification/failure_message.png")

        browser.close()

if __name__ == "__main__":
    run()
