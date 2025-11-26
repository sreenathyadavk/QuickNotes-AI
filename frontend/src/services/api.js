/**
 * API Service
 * Connects to the local Python backend running on port 8001.
 */

const API_URL = "http://localhost:8001/api/generate";

export const generateContent = async (text, mode = 'summarize') => {
    console.log(`[API] Sending request... Mode: ${mode}, Text Length: ${text.length}`);

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                text: text,
                mode: mode,
                model: "llama3.1:8b"
            }),
        });

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.detail || `API Error: ${response.statusText}`);
        }

        const data = await response.json();
        //console.log("[API] Response received:", data);
        return data;

    } catch (error) {
        console.error("[API] Request failed:", error);
        throw error; // Re-throw to be handled by the component
    }
};
