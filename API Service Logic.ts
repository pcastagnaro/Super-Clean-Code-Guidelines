interface UserData {
  id: string;
  bio: string;
}

/**
 * Encapsulates boundary conditions and handles output encoding.
 */
function encodeUserBio(bio: string): string {
  // Simple example of HTML entity encoding to prevent XSS
  return bio.replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

/**
 * Query function: Returns data without side effects.
 * Small size: Under 20 lines.
 */
export async function getUserProfile(userId: string): Promise<UserData> {
  if (!userId) throw new Error("User ID required");

  const rawData = await fetch(`/api/users/${userId}`); 
  const data: UserData = await rawData.json();

  return {
    ...data,
    bio: encodeUserBio(data.bio) 
  };
}
