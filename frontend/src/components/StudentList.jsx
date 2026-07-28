/**
 * StudentList
 * -----------
 * Displays every student in a table. Purely presentational - it
 * receives the list of students as a prop and calls back up to the
 * parent when the user clicks View, Edit, or Delete.
 */
function StudentList({ students, onView, onEdit, onDelete }) {
  if (students.length === 0) {
    return <p className="empty-state">No students yet. Add one using the form above.</p>;
  }

  return (
    <table className="student-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Email</th>
          <th>Age</th>
          <th>Course</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {students.map((student) => (
          <tr key={student.id}>
            <td>{student.id}</td>
            <td>{student.name}</td>
            <td>{student.email}</td>
            <td>{student.age}</td>
            <td>{student.course}</td>
            <td className="actions-cell">
              <button className="btn btn-small" onClick={() => onView(student.id)}>
                View
              </button>
              <button className="btn btn-small btn-edit" onClick={() => onEdit(student)}>
                Edit
              </button>
              <button className="btn btn-small btn-delete" onClick={() => onDelete(student.id)}>
                Delete
              </button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default StudentList;
