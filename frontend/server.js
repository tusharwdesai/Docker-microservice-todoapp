const express = require('express');
const bodyParser = require('body-parser');
const path = require('path');
const cors = require('cors');
const app = express();
const PORT = 3000;
const fs = require("fs");

const API_BASE_URL = process.env.API_BASE_URL || "http://127.0.0.1:4000";

// Middleware
app.use(cors());
app.use(bodyParser.json());

// ✅ Serve everything except env.js as static
app.use(express.static(path.join(__dirname, "public"), {
  extensions: ['html']
}));

// ✅ Dynamically serve env.js
app.get("/env.js", (req, res) => {
  const templatePath = path.join(__dirname, "public", "env.template.js");
  const template = fs.readFileSync(templatePath, "utf8");
  
  // Replace placeholder with actual value
  const output = template.replace("$API_BASE_URL", API_BASE_URL);

  res.setHeader("Content-Type", "application/javascript");
  res.send(output);
});

// Start server
app.listen(PORT, () => {
   console.log(`Frontend running on http://localhost:${PORT}`);
  console.log(`Using API_BASE_URL=${API_BASE_URL}`);
});