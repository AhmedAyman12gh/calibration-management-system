const API_BASE = "http://127.0.0.1:8000";

let TOKEN = sessionStorage.getItem("token") || null;


// Generate headers for authenticated API requests
function getAuthHeaders() {
    return {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${TOKEN}`
    };
}


// Login
async function apiLogin(username, password) {

    const formData = new URLSearchParams();

    formData.append("username", username);
    formData.append("password", password);


    const response = await fetch(`${API_BASE}/auth/login`, {
        method: "POST",

        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },

        body: formData
    });


    if (!response.ok) {
        throw new Error("Login failed");
    }


    const data = await response.json();


    // Save JWT token
    TOKEN = data.access_token;
    sessionStorage.setItem("token", TOKEN);


    return data;
}



async function apiGetInstruments() {
    const response = await fetch(`${API_BASE}/instruments/`, {
        method: "GET",
        headers: getAuthHeaders()
    });

    if (!response.ok) {
        throw new Error(`Failed to fetch instruments: ${response.status}`);
    }

    return await response.json();
}


async function apiGetInstrument(id) {
    const response = await fetch(`${API_BASE}/instruments/${id}`, {
        method: "GET",
        headers: getAuthHeaders()
    });

    if (!response.ok) {
        throw new Error(`Failed to fetch instrument: ${response.status}`);
    }

    return await response.json();
}


async function apiCreateInstrument(data) {
    const response = await fetch(`${API_BASE}/instruments/`, {
        method: "POST",
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Failed to create instrument");
    }

    return await response.json();
}


async function apiUpdateInstrument(id, data) {
    const response = await fetch(`${API_BASE}/instruments/${id}`, {
        method: "PATCH",
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Failed to update instrument");
    }

    return await response.json();
}


async function apiDeleteInstrument(id) {
    const response = await fetch(`${API_BASE}/instruments/${id}`, {
        method: "DELETE",
        headers: getAuthHeaders()
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Failed to delete instrument");
    }

    return await response.json();
}