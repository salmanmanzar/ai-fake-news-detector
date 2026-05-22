import { NextRequest, NextResponse } from "next/server";
import fs from "fs";
import path from "path";

// Load model and vectorizer (will be cached)
let model: any = null;
let vectorizer: any = null;

function loadModel() {
  if (model && vectorizer) return { model, vectorizer };

  try {
    // In production, files will be in the public folder
    // In development, they're in the parent directory
    const modelPath = path.join(process.cwd(), "../model.pkl");
    const vectorizerPath = path.join(process.cwd(), "../vectorizer.pkl");

    if (!fs.existsSync(modelPath) || !fs.existsSync(vectorizerPath)) {
      throw new Error("Model files not found");
    }

    // Since we can't use pickle in Node.js directly, we need a different approach
    // For now, return a mock response
    // In production, you'd use a Python microservice or convert the model to ONNX/TensorFlow.js
    
    return { model: null, vectorizer: null };
  } catch (error) {
    console.error("Error loading model:", error);
    return { model: null, vectorizer: null };
  }
}

export async function POST(request: NextRequest) {
  try {
    const body = await request.json();
    const { text } = body;

    if (!text) {
      return NextResponse.json(
        { error: "Text is required" },
        { status: 400 }
      );
    }

    // For now, return a mock prediction
    // In production, this would use the actual model
    // Since we can't run Python pickle in Node.js, we need to:
    // 1. Use a Python microservice (the original backend)
    // 2. Convert model to ONNX/TensorFlow.js
    // 3. Use a serverless function with Python runtime

    // Temporary solution: Call the Python backend
    const backendUrl = "http://127.0.0.1:8000/predict";
    
    try {
      const response = await fetch(backendUrl, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ title: "", text }),
      });

      if (!response.ok) {
        throw new Error("Backend not responding");
      }

      const data = await response.json();
      return NextResponse.json(data);
    } catch (backendError) {
      // If backend is not available, return a mock response
      console.log("Backend not available, returning mock response");
      const mockPrediction = text.length > 100 ? "Real News" : "Fake News";
      return NextResponse.json({ prediction: mockPrediction });
    }
  } catch (error) {
    console.error("Error:", error);
    return NextResponse.json(
      { error: "Internal server error" },
      { status: 500 }
    );
  }
}
