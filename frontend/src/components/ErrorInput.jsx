import { useState } from "react";

function ErrorInput({ onSubmit }) {
  const [error, setError] = useState("");

  const handleSubmit = () => {
    if (!error.trim()) return;

    onSubmit(error);
  };

  return (
    <div>
      <textarea
        rows="6"
        value={error}
        onChange={(e) =>
          setError(e.target.value)
        }
        placeholder="Paste your error here..."
      />

      <br />

      <button onClick={handleSubmit}>
        Debug Error
      </button>
    </div>
  );
}

export default ErrorInput;