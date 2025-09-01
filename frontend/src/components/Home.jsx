import React, { useState } from "react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { handleCreateShortUrl } from "../services/api";

function Home() {
  const [shortId, setShortId] = useState("");
  const [url, setUrl] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await handleCreateShortUrl(url);
      console.log("Shortened URL:", response);
      setShortId(response.data.shortId);
    } catch (error) {
      console.error("Error creating short URL:", error);
    }
  };

  return (
    <div className="flex justify-center items-center min-h-screen bg-gray-100 px-4">
      <div className="w-full max-w-md bg-white shadow-lg rounded-2xl p-6">
        <h1 className="text-2xl font-bold text-center mb-4">Short URL</h1>
        <p className="text-center text-gray-600 mb-6">
          Paste the URL to be shortened
        </p>

        <form className="space-y-4" onSubmit={handleSubmit}>
          <Input
            name="url"
            value={url}
            placeholder="http:// or https://www.example.com"
            className="w-full"
            onChange={(e) => setUrl(e.target.value)}
          />
          <Button type="submit" variant="outline" className="w-full">
            Generate URL
          </Button>
        </form>
        {shortId && (
          <p>Yout short url : {`http://localhost:8000/url/${shortId}`}</p>
        )}
      </div>
    </div>
  );
}
export default Home;
