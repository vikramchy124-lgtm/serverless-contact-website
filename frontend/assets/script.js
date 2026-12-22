
// API Gateway endpoint
// We will add the real AWS endpoint later.
const API_URL = "";

const contactForm = document.getElementById("contact-form");
const formStatus = document.getElementById("form-status");

contactForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const message = document.getElementById("message").value.trim();

    // Basic validation
    if (!name || !email || !message) {
        formStatus.textContent = "Please complete all fields.";
        return;
    }

    if (name.length > 100 || email.length > 254 || message.length > 5000) {
        formStatus.textContent = "One or more fields are too long.";
        return;
    }

    if (!API_URL) {
        formStatus.textContent =
            "Contact form backend is not connected yet. Please try again later.";
        return;
    }

    const submitButton = contactForm.querySelector("button");
    submitButton.disabled = true;
    submitButton.textContent = "Sending...";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                email: email,
                message: message
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Failed to send message.");
        }

        formStatus.textContent =
            "Message sent successfully! Thank you for contacting me.";

        contactForm.reset();

    } catch (error) {
        console.error("Contact form error:", error);

        formStatus.textContent =
            "Unable to send your message. Please try again later.";

    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Send Message";
    }
});
