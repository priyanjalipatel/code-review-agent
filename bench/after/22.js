// Returns the three highest scores, highest first.
function topScores(scores) {
  const sorted = [...scores].sort((a, b) => b - a);
  return sorted.slice(0, 3);
}

module.exports = { topScores };
