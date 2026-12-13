const { approveCode } = require("../services/code.service");

async function approveController(req, res, next) {
  try {
    const { codeFileId, status, notes } = req.body;
    if (!codeFileId || !status) {
      return res.status(400).json({ message: "codeFileId and status are required" });
    }

    if (!["approved", "rejected"].includes(status)) {
      return res.status(400).json({ message: "status must be approved or rejected" });
    }

    const result = await approveCode({
      codeFileId,
      approverId: req.user.id,
      status,
      notes
    });

    return res.json({ message: "Approval decision recorded", ...result });
  } catch (error) {
    return next(error);
  }
}

module.exports = { approveController };