import axios from "axios";

const getConfig = () => ({
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json",
  },
});

export const handleCreateShortUrl = async (url) => {
  return await axios.post(
    `${import.meta.env.VITE_BACKEND_API}/url/`,
    { redirectURL: url },
    getConfig()
  );
};
