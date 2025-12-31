const express = require('express');
const axios = require('axios');
const app = express();

app.get('/', async (req, res) => {
    try {
        // මෙතන 'product-service' කියන්නේ Container Name එක!
        const response = await axios.get('http://product-service:5000/products');
        const products = response.data;

        let html = '<h1>Welcome to Mini-Shop</h1><ul>';
        products.forEach(p => {
            html += `<li>${p.name} - $${p.price}</li>`;
        });
        html += '</ul>';

        res.send(html);
    } catch (error) {
        res.send('Error fetching products');
    }
});

app.listen(3000, () => console.log('UI running on port 3000'));