


import { arrayBufferToBase64, pemToRSAKey } from './crypto';

export async function callSecureApi(payload) {
  const encoder = new TextEncoder();
  const jsonData = encoder.encode(JSON.stringify(payload));
  console.log("payload===", payload)
  const aesKey = window.crypto.getRandomValues(new Uint8Array(32));
  const iv = window.crypto.getRandomValues(new Uint8Array(16));

  const cryptoKey = await window.crypto.subtle.importKey(
    "raw", aesKey, { name: "AES-CBC" }, false, ["encrypt"]
  );

  const encryptedData = await window.crypto.subtle.encrypt(
    { name: "AES-CBC", iv }, cryptoKey, jsonData
  );
  console.log(">>>>>>", encryptedData)
  const pem = await fetch("http://127.0.0.1:8000/api/public-key/").then(res => res.text());
  // if (!res.ok) throw new Error(`HTTP error ${res.status}`);
  // const pem = await res.text();
  const publicKey = await pemToRSAKey(pem);

  const encryptedKey = await window.crypto.subtle.encrypt(
    { name: "RSA-OAEP", hash: "SHA-256"}, publicKey, aesKey
  );
  const encryptedIV = await window.crypto.subtle.encrypt(
    { name: "RSA-OAEP", hash: "SHA-256" }, publicKey, iv
  )
  const response = await fetch("http://127.0.0.1:8000/api/secure-request/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-AES-KEY":arrayBufferToBase64(encryptedKey),
      "X-AES-IV":arrayBufferToBase64(encryptedIV)

     },
    body: JSON.stringify({
      data: arrayBufferToBase64(encryptedData)
    })
  });
  // const ret = await response.json();
  return await response.json();
}
