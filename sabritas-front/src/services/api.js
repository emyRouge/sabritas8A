import axios from "axios";

const BASE_URL = "http://127.0.0.1:8000/api";

// ─────────────────────────────────────────────────────────────────────────────
// CONFIGURACIÓN AES
// Debe coincidir EXACTAMENTE con settings.py del backend
// ─────────────────────────────────────────────────────────────────────────────
const AES_SECRET_KEY = "MiClaveSecreta32BytesExactoAqui!"; // 32 chars → AES-256
const AES_IV         = "VectorInicial16B";                  // 16 chars

// Convierte string a Uint8Array
const strToBytes = (str) => new TextEncoder().encode(str);

// Convierte Uint8Array a string base64
const toBase64 = (buffer) =>
  btoa(String.fromCharCode(...new Uint8Array(buffer)));

// Convierte string base64 a Uint8Array
const fromBase64 = (b64) =>
  Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));

// Importa la key para Web Crypto API
const importKey = async () => {
  return crypto.subtle.importKey(
    "raw",
    strToBytes(AES_SECRET_KEY),
    { name: "AES-CBC" },
    false,
    ["encrypt", "decrypt"]
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// CIFRAR  →  dict → ciphertext base64
// ─────────────────────────────────────────────────────────────────────────────
const encryptPayload = async (data) => {
  const key = await importKey();
  const iv  = strToBytes(AES_IV);
  const plaintext = strToBytes(JSON.stringify(data));

  const encrypted = await crypto.subtle.encrypt(
    { name: "AES-CBC", iv },
    key,
    plaintext
  );

  return toBase64(encrypted);
};

// ─────────────────────────────────────────────────────────────────────────────
// DESCIFRAR  →  ciphertext base64 → dict
// ─────────────────────────────────────────────────────────────────────────────
const decryptPayload = async (ciphertextB64) => {
  const key = await importKey();
  const iv  = strToBytes(AES_IV);
  const enc = fromBase64(ciphertextB64);

  const decrypted = await crypto.subtle.decrypt(
    { name: "AES-CBC", iv },
    key,
    enc
  );

  return JSON.parse(new TextDecoder().decode(decrypted));
};

// ─────────────────────────────────────────────────────────────────────────────
// API CALLS
// ─────────────────────────────────────────────────────────────────────────────

// GET — recibe respuesta cifrada, la descifra y regresa el array
export const getSabritas = async () => {
  const res = await axios.get(`${BASE_URL}/sabritas/`);
  
  console.log("Respuesta cruda del servidor:", res.data);
  console.log("Ciphertext recibido:", res.data.ciphertext);
  
  const plain = await decryptPayload(res.data.ciphertext);
  
  console.log("Datos descifrados:", plain);
  return plain;
};

// CREATE — cifra en el front, manda solo ciphertext
export const createSabrita = async (data) => {
  const ciphertext = await encryptPayload(data);
  const res = await axios.post(`${BASE_URL}/sabritas/create/`, { ciphertext });
  return await decryptPayload(res.data.ciphertext);
};

// UPDATE — cifra en el front, manda solo ciphertext
export const updateSabrita = async (id, data) => {
  const ciphertext = await encryptPayload(data);
  const res = await axios.put(`${BASE_URL}/sabritas/${id}/`, { ciphertext });
  return await decryptPayload(res.data.ciphertext);
};

// DELETE — no manda body, solo descifra la respuesta
export const deleteSabrita = async (id) => {
  const res = await axios.delete(`${BASE_URL}/sabritas/${id}/delete/`);
  return await decryptPayload(res.data.ciphertext);
};