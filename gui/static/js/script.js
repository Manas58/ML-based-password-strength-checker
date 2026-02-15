function togglePasswordVisibility()
{
    const password =
        document.getElementById("password");

    const eyeOpen =
        document.getElementById("eyeOpen");

    const eyeClosed =
        document.getElementById("eyeClosed");

    if (password.type === "password")
    {
        password.type = "text";

        eyeOpen.style.display = "none";
        eyeClosed.style.display = "block";
    }
    else
    {
        password.type = "password";

        eyeOpen.style.display = "block";
        eyeClosed.style.display = "none";
    }
}


// CHECK PASSWORD
async function checkPassword()
{
    const password =
        document.getElementById("password").value;

    if (!password)
        return;

    const response =
        await fetch("/check",
        {
            method: "POST",

            headers:
            {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(
            {
                password: password
            })
        });

    const result = await response.json();

    document.getElementById("strength").innerText =
        "Strength: " + result.strength;

    document.getElementById("score").innerText =
        "Score: " + result.score;

    document.getElementById("entropy").innerText =
        "Entropy: " + result.entropy;

    document.getElementById("crack_time").innerText =
        "Crack Time: " + result.crack_time;

    updateMeter(result.score);
}


// UPDATE METER
function updateMeter(score)
{
    const bar =
        document.getElementById("meter-bar");

    bar.style.width =
        score + "%";

    if (score < 40)
        bar.style.background = "#ff4d4d";

    else if (score < 70)
        bar.style.background = "#ffc107";

    else
        bar.style.background = "#00e676";
}


// DARK MODE
const toggle =
    document.getElementById("darkToggle");

toggle.addEventListener("change", function()
{
    document.body.classList.toggle("dark");

    localStorage.setItem(
        "darkMode",
        document.body.classList.contains("dark")
    );
});


window.onload = function()
{
    if (localStorage.getItem("darkMode") === "true")
    {
        document.body.classList.add("dark");
        toggle.checked = true;
    }
};