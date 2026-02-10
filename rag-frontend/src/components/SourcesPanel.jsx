export default function SourcesPanel({ source, activeSource }) {
    if(!activeSource) return null
    const sourceData = sources.filter(
        s => s.source === activeSource
    )

    return (
        <div className="mt-4 border rounded-lg p-4 bg-gray-50">
            <h3 className="font-semibold mb-2">
                Source: {activeSource}
            </h3>
            {sourceData.map((s, idx) => (
                <p key={idx} className="text-sm text-gray-700 mb-2">
                    {s.content}
                </p>
            ))}
        </div>
    )
}