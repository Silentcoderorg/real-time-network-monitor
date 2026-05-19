async function fetchPackets() {
    const res = await fetch("/packets");
    const data = await res.json();

    const table = document.getElementById("table-body");
    table.innerHTML = "";

    data.forEach(packet => {
        const row = `
            <tr>
                <td>${packet.src}</td>
                <td>${packet.dst}</td>
                <td>${packet.protocol}</td>
                <td>${packet.length}</td>
            </tr>
        `;
        table.innerHTML += row;
    });
}

setInterval(fetchPackets, 2000);