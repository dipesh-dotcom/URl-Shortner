import React from "react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";

function Home() {
  return (
    <>
      <div>
        <h1>Short URL</h1>
        <div>
          <h3>Paste the URL to be shortner</h3>
          <div>
            <from>
              <Input
                name="url"
                placeholder="http:// or https://www.example.com"
              />
            </from>
            <Button variant="outline">Generate Url</Button>
          </div>
        </div>
      </div>
    </>
  );
}
export default Home;
