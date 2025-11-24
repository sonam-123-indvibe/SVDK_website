// src/components/OurStudents.js
import React from "react";
import { students } from "../students.js";
import "./OurStudents.css";

export default function OurStudents() {
  return (
    <div className="our-students-section">
      <h2>Our Successful Students</h2>
      <div className="students-grid">
        {students.map((student) => (
          <div key={student.id} className="student-card">
            <img src={student.image} alt={student.name} className="student-img" />
            <div className="student-info">
              <h3>{student.name}</h3>
              <p><strong>Package:</strong> {student.package}</p>
              <p><strong>Company:</strong> {student.company}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
