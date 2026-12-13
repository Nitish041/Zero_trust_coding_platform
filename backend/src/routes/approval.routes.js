const express = require("express");
const { authMiddleware } = require("../middleware/auth");
const { requireRole } = require("../middleware/roles");
const { approveController } = require("../controllers/approval.controller");

const router = express.Router();

router.post("/approve", authMiddleware, requireRole("owner"), approveController);

module.exports = router;