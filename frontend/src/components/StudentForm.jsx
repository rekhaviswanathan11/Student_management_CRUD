import { useState, useEffect } from "react";

/**
 * StudentForm
 * -----------
 * One form, two jobs:
 *  - If `editingStudent` is null      -> behaves as the CREATE form
 *  - If `editingStudent` is an object -> pre-fills fields and behaves as UPDATE
 *
 * It doesn't call the API itself - it just collects input and calls
 * onSubmit(data), letting the parent (App.jsx) decide whether that
 * means createStudent() or updateStudent().
 */
function StudentForm({ editingStudent, onSubmit, onCancel }) {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    age: "",
    course: "",
  });

  // Whenever we start editing a different student, refill the form
  useEffect(() => {
    if (editingStudent) {
      setFormData({
        name: editingStudent.name,
        email: editingStudent.email,
        age: editingStudent.age,
        course: editingStudent.course,
      });
    } else {
      setFormData({ name: "", email: "", age: "", course: "" });
    }
  }, [editingStudent]);

  function handleChange(e) {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  }

  function handleSubmit(e) {
    e.preventDefault();
    onSubmit({ ...formData, age: Number(formData.age) });
  }

  return (
    <form className="student-form" onSubmit={handleSubmit}>
      <h2>{editingStudent ? "Update Student" : "Add New Student"}</h2>

      <label>
        Name
        <input
          name="name"
          value={formData.name}
          onChange={handleChange}
          placeholder="e.g. Asha Rao"
          required
        />
      </label>

      <label>
        Email
        <input
          type="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
          placeholder="e.g. [email protected]"
          required
        />
      </label>

      <label>
        Age
        <input
          type="number"
          name="age"
          min="1"
          value={formData.age}
          onChange={handleChange}
          required
        />
      </label>

      <label>
        Course
        <input
          name="course"
          value={formData.course}
          onChange={handleChange}
          placeholder="e.g. Computer Science"
          required
        />
      </label>

      <div className="form-actions">
        <button type="submit" className="btn btn-primary">
          {editingStudent ? "Save Changes" : "Add Student"}
        </button>
        {editingStudent && (
          <button type="button" className="btn btn-secondary" onClick={onCancel}>
            Cancel
          </button>
        )}
      </div>
    </form>
  );
}

export default StudentForm;
