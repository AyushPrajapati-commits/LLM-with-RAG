export function parseCitations(answer) {
    const regex = /\[Source: \s*(.*?)\]/g
    const sources = []
    let match

    while ((match = regex.exec(answer)) !== null){
        sources.push(match[1])
    }

    return [...new Set(sources)] //remove duplicates
}