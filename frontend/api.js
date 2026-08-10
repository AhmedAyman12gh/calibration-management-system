const API_BASE = "http://127.0.0.1:8000";

let TOKEN = sessionStorage.getItem("token") || null;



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


    TOKEN = data.access_token;

    sessionStorage.setItem("token", TOKEN);
    console.log(username, password);
    console.log(formData.toString());


    return data;
}



async function apiGetInstruments() {
    console.log("TOKEN:", TOKEN);

    const response = await fetch(`${API_BASE}/instruments`, {
        method: "GET",
        headers: {
            "Authorization": `Bearer ${TOKEN}`
        }
    });

    console.log("Status:", response.status);
    console.log("Response:", await response.text());
}