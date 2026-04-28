async function getBackendURL() {
    const response = await fetch("/backend-url-proxy");
    const data = await response.json();
    return data.backend_url;
}

async function generateAvatar() {
    const backend = await getBackendURL();

    const payload = {
        image_path: document.getElementById("image_path").value,
        config_path: "configs/ssdnerf_avatar_uncond_thuman_conv_16bit.py",
        checkpoint_path: "work_dirs/avatar_model.pth"
    };

    const response = await fetch(backend + "/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });

    const result = await response.json();
    console.log(result);

    const statusBox = document.getElementById("status");
    statusBox.innerText = "Job queued: " + result.job_id;
}

