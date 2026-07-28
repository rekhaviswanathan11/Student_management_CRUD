/**
 * api.js
 * ------
 * This is the ONLY file that talks to the backend over HTTP.
 * Every function here:
 *   1. Builds an HTTP request (method + url + optional JSON body)
 *   2. Sends it with fetch()
 *   3. Waits for the HTTP response
 *   4. Converts the response body from JSON back into a JS object
 *
 * Keeping all this in one file means our React components never need
 * to know about URLs or fetch() directly - they just call
 * getAllStudents(), createStudent(data), etc.
 */

const BASE_URL = "http://localhost:8000";

// Helper: turns a fetch response into JSON, or throws a readable error
async function handleResponse(response) {
  if (!response.ok) {
    // response.ok is false for 4xx/5xx status codes
    const errorBody = await response.json().catch(() => ({}));
    const message = errorBody.detail
      ? JSON.stringify(errorBody.detail)
      : `Request failed with status ${response.status}`;
    throw new Error(message);
  }
  // 204 No Content has no body to parse
  if (response.status === 204) return null;
  return response.json();
}

// CREATE -> POST /students
export async function createStudent(student) {
  const response = await fetch(`${BASE_URL}/students`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(student),
  });
  return handleResponse(response);
}

// READ ALL -> GET /students
export async function getAllStudents() {
  const response = await fetch(`${BASE_URL}/students`);
  return handleResponse(response);
}

// READ ONE -> GET /students/:id
export async function getStudent(id) {
  const response = await fetch(`${BASE_URL}/students/${id}`);
  return handleResponse(response);
}

// UPDATE -> PUT /students/:id
export async function updateStudent(id, student) {
  const response = await fetch(`${BASE_URL}/students/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(student),
  });
  return handleResponse(response);
}

// DELETE -> DELETE /students/:id
export async function deleteStudent(id) {
  const response = await fetch(`${BASE_URL}/students/${id}`, {
    method: "DELETE",
  });
  return handleResponse(response);
}
