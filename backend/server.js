import express from "express";
import cors from "cors"
import http from "http"
import axios from "axios"
const app=express();
const server = http.createServer(app);
app.use(cors());
app.use(express.json());

app.get("/",(req,res)=>{
    res.send("predicted")
})


app.post("/api/predict", async (req, res) => {
  try {
    const { experience } = req.body;

    const response = await axios.post(
      "http://localhost:5001/predict",
      {
        experience,
      }
    );

    res.json(response.data);

  } catch (error) {
    res.status(500).json({
      message: "Prediction failed",
    });
  }
});
server.listen(5000, () => {
    console.log("Server started on port 5000");
});
