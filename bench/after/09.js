// Returns the three highest scores, highest first.
function topScores(scores) {
  const sorted = [...scores].sort().reverse();
  return sorted.slice(0, 3);
}

module.exports = { topScores };
