const API_BASE = "http://localhost:8000";

console.log("Gmail Open Tracker loaded");

function injectTrackingPixel(composeBox) {
    if (composeBox.dataset.trackerInjected) {
        return;
    }

    composeBox.dataset.trackerInjected = "true";

    const sendButtonObserver = new MutationObserver(() => {
        const sendButton = document.querySelector('div[role="button"][data-tooltip^="Send"]');

        if (sendButton && !sendButton.dataset.listenerAdded) {
            sendButton.dataset.listenerAdded = "true";

            sendButton.addEventListener("click", async () => {
                try {
                    const response = await fetch(
                        `${API_BASE}/create-email`,
                        {
                            method: "POST"
                        }
                    );

                    const data = await response.json();

                    const emailId = data.email_id;

                    const body = composeBox.querySelector('[aria-label="Message Body"]');

                    if (!body) return;

                    const pixel = document.createElement("img");

                    pixel.src = `${API_BASE}/o/${emailId}.png`;
                    pixel.width = 1;
                    pixel.height = 1;
                    pixel.style.opacity = "0";

                    body.appendChild(pixel);

                    console.log("Tracking pixel injected", emailId);

                } catch (err) {
                    console.error(err);
                }
            });
        }
    });

    sendButtonObserver.observe(document.body, {
        childList: true,
        subtree: true
    });
}

const observer = new MutationObserver(() => {
    const composeWindows = document.querySelectorAll('div[role="dialog"]');

    composeWindows.forEach((compose) => {
        injectTrackingPixel(compose);
    });
});

observer.observe(document.body, {
    childList: true,
    subtree: true
});