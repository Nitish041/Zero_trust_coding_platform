import { ethers } from "ethers";

const CONTRACT_ADDRESS = import.meta.env.VITE_AUDIT_CONTRACT_ADDRESS || "";
const SEPOLIA_CHAIN_ID = 11155111n;
const ABI = [
  "function recordVersion(string projectId, bytes32 codeHash) returns (uint256 versionId)"
];

export function auditEnabled() {
  return Boolean(CONTRACT_ADDRESS);
}

export async function hashSourceCode(sourceCode) {
  const bytes = new TextEncoder().encode(sourceCode);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, "0")).join("");
}

export async function anchorCodeVersion({ projectId, codeHash }) {
  if (!auditEnabled()) return { skipped: true, reason: "VITE_AUDIT_CONTRACT_ADDRESS is not configured" };
  if (!window.ethereum) throw new Error("Install MetaMask to anchor code on Sepolia");

  const provider = new ethers.BrowserProvider(window.ethereum);
  const network = await provider.getNetwork();
  if (network.chainId !== SEPOLIA_CHAIN_ID) {
    throw new Error("Switch MetaMask to the Sepolia network");
  }
  const signer = await provider.getSigner();
  const contract = new ethers.Contract(CONTRACT_ADDRESS, ABI, signer);
  const transaction = await contract.recordVersion(projectId, `0x${codeHash}`);
  await transaction.wait();
  return { transactionHash: transaction.hash };
}
