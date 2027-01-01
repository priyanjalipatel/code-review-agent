async function loadProfile(userId) {
  const response = await fetch(`/api/users/${encodeURIComponent(userId)}`);
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  const user = await response.json();
  return { id: user.id, name: user.name };
}

module.exports = { loadProfile };
