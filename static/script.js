document.getElementById("studentForm")
.addEventListener("submit", async function(e){

    e.preventDefault();

    const studentData = {
        name: document.getElementById("name").value,
        regno: document.getElementById("regno").value,
        email: document.getElementById("email").value,
        phone: document.getElementById("phone").value
    };

    const response = await fetch("/submit", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(studentData)
    });

    const data = await response.json();

    document.getElementById("message")
    .innerText = data.message;

    document.getElementById("studentForm")
    .reset();
});