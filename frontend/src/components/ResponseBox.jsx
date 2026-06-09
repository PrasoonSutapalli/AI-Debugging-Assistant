function ResponseBox({ answer }) {

  if (!answer) return null;

  return (
    <div className="response-box">

      <h2>Analysis</h2>

      <pre>
        {answer}
      </pre>

    </div>
  );
}

export default ResponseBox;