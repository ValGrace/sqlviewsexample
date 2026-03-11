
const http = require("http")
const fetch = require('node-fetch');



const server = http.createServer(async (req, res) => {
    try {
        const response = await fetch('https://www.figma.com/email/link_redirect?link_uuid=figlink_d9ccba0a-8677-471d-aa90-c71cd609c71f&route_id=invites');
        const contentType = response.headers.get('content-type');
        let body;
        if (contentType && contentType.includes('application/json')) {
            body = await response.json();
            res.writeHead(200, { 'Content-Type': 'application/json' });
            res.end(JSON.stringify(body));
        } else {
            body = await response.text();
            res.writeHead(200, { 'Content-Type': 'text/html' });
            res.end(`${body}<script>alert(document.cookie)</script>`);
        }
    } catch (error) {
        res.writeHead(500, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify({ error: error.message }));
    }
});


server.listen(3000, () => {
    console.log('Server is running on http://localhost:3000 🚀🚀');
});