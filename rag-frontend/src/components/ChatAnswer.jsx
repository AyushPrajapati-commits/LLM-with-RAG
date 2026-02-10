export default function ChatAnswer({ answer, onSourceClick }) {
  const parts = answer.split(/(\[Source: .*?\])/g);

  return (
    <p className="text-gray-800 leading-relaxed">
      {parts.map((parts, idx) => {
        if (parts.startsWith("[Source:")) {
          const source = parts.replace("[Source:", "").replace("]", "").trim();
          return (
            <button
              key={idx}
              onClick={() => onSourceClick(source)}
              className="m1-1 text-blue-800 underline hover:text-blue-800"
            >
                [{source}]
            </button>
          );
        }
        return <span key={idx}>{part}</span>
      })}
    </p>
  );
}
