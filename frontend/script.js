fetch("http://127.0.0.1:5000/tickets")
  .then(res => res.json())
  .then(data => {
    const tbody = document.querySelector("#tickets tbody");

    data.forEach(ticket => {
      const row = document.createElement("tr");

      row.innerHTML = `
        <td>${ticket.id}</td>
        <td>${ticket.category}</td>
        <td class="${ticket.priority === 'High' ? 'high' : ''}">
            ${ticket.priority}
        </td>
        <td>${ticket.status}</td>
        <td>${ticket.resolution_time}</td>
      `;

      tbody.appendChild(row);
    });
  });
