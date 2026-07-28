import { useState, useEffect } from "react";
import {
  getAllStudents,
  getStudent,
  createStudent,
  updateStudent,
  deleteStudent,
} from "./api";
import StudentForm from "./components/StudentForm";
import StudentList from "./components/StudentList";
import StudentDetail from "./components/StudentDetail";
import "./App.css";

function App() {
  const [students, setStudents] = useState([]);
  const [editingStudent, setEditingStudent] = useState(null); // null = create mode
  const [viewedStudent, setViewedStudent] = useState(null);   // for the detail modal
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [formKey, setFormKey] = useState(0); // bump this to force the form to clear itself


  // Load all students once when the app first mounts (GET /students)
  useEffect(() => {
    loadStudents();
  }, []);

  async function loadStudents() {
    try {
      setLoading(true);
      const data = await getAllStudents();
      setStudents(data);
      setError("");
    } catch (err) {
      setError("Could not reach the server. Is the FastAPI backend running on port 8000?");
    } finally {
      setLoading(false);
    }
  }

  // Called by StudentForm's onSubmit - decides CREATE vs UPDATE
  async function handleFormSubmit(formData) {
    try {
      if (editingStudent) {
        await updateStudent(editingStudent.id, formData);
      } else {
        await createStudent(formData);
      }
      setEditingStudent(null);
      setFormKey((prev) => prev + 1); // forces StudentForm to remount with blank fields
      await loadStudents(); // refresh the table with the latest data
      setError("");
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleView(id) {
    try {
      const student = await getStudent(id);
      setViewedStudent(student);
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleDelete(id) {
    if (!window.confirm("Delete this student record? This cannot be undone.")) return;
    try {
      await deleteStudent(id);
      await loadStudents();
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>Student Management System</h1>
        <p>React (frontend) + FastAPI (backend) + SQL (database)</p>
      </header>

      {error && <div className="error-banner">{error}</div>}

      <StudentForm
        key={formKey}
        editingStudent={editingStudent}
        onSubmit={handleFormSubmit}
        onCancel={() => setEditingStudent(null)}
      />

      <h2 className="section-title">All Students</h2>
      {loading ? (
        <p>Loading students...</p>
      ) : (
        <StudentList
          students={students}
          onView={handleView}
          onEdit={setEditingStudent}
          onDelete={handleDelete}
        />
      )}

      <StudentDetail student={viewedStudent} onClose={() => setViewedStudent(null)} />
    </div>
  );
}

export default App;
