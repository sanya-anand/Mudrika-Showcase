//7th
import Avatar3D from "./Avatar3D";

import React, { useState, useRef, useEffect } from "react";
import "./App.css";

function App() {
  const [page, setPage] = useState("splash");

  const [fadeOut, setFadeOut] = useState(false);

useEffect(() => {
  if (page === "splash") {
    setTimeout(() => setPage("home"), 4500);
  }
}, [page]);

  const [previewURL, setPreviewURL] = useState(null);
  const [fileType, setFileType] = useState(""); // "audio" or "video"

  const [mode, setMode] = useState("");
  const [isProcessing, setIsProcessing] = useState(false);
  const [avatarAction, setAvatarAction] = useState("");
  const [isRecording, setIsRecording] = useState(false);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [currentAction, setCurrentAction] = useState(null);

  const [animationQueue, setAnimationQueue] = useState([]);

  const [currentEmotion, setCurrentEmotion] = useState(null);
  const [replayTrigger, setReplayTrigger] = useState(0);
const [isPaused, setIsPaused] = useState(false);

  const [theme, setTheme] = useState("dark");

  const mediaRecorderRef = useRef(null);
  const audioChunksRef = React.useRef([]);

  const sendToBackend = async (audioBlob) => {
  try {
    setIsProcessing(true);

    const formData = new FormData();
    formData.append("audio", audioBlob);

    const response = await fetch("http://127.0.0.1:5000/process-audio", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();
    console.log("Emotion from backend:", data.emotion);
    // setCurrentEmotion(data.emotion || null);
    console.log("Backend response:", data);

    setCurrentEmotion(data.emotion?.label || null);

    console.log("Backend response:", data);

    const tokens = data.actions || [];

    if (Array.isArray(tokens) && tokens.length > 0) {
      setAnimationQueue(tokens);
      setCurrentIndex(0);
      setCurrentAction(tokens[0]);
    } else {
      setAnimationQueue(["hello"]);
      setCurrentIndex(0);
      setCurrentAction("hello");
    }

    console.log("Animation queue received:", tokens);
  } catch (error) {
    console.error("Backend error:", error);
    alert("Backend not connected. Using demo output.");

    setAnimationQueue(["hello"]);
    setCurrentIndex(0);
    setCurrentAction("hello");
  } finally {
    setIsProcessing(false);
  }
  
};

  // const sendToBackend = async (audioBlob) => {
  //   try {
  //   setIsProcessing(true);
  //   const formData = new FormData();
  //   formData.append("audio", audioBlob);

   
  //     const response = await fetch("http://127.0.0.1:5000/process-audio", {
  //       method: "POST",
  //       body: formData,
  //     });
  //     // const data = await response.json();
  //     // console.log("Backend Response:",data)
  //     // setAvatarAction(data.animations?.join(", ") || "hello");
  //     const data = await response.json();

  //     if (data.animations && Array.isArray(data.animations)) {
  //       setAnimationQueue(data.animations);
  //       setCurrentIndex(0);
  //       setCurrentAction(data.animations[0]);

  //     } else {
  //       setAnimationQueue(["hello"]); // fallback demo
  //     }
  //     console.log("Animation queue received:", data.animations);


  //   } catch (error) {
  //     setAvatarAction("hello");
  //     console.error("Backend error:",error);
  //     alert("Backend not connected. Using demo output.");
  //   }
  //   setIsProcessing(false);
  // };

  const startRecording = async () => {
    try {
      console.log("MediaRecorder supported...",typeof MediaRecorder !== "undefined");
      console.log("Requesting microph access...");
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      console.log("Microph access granted...");
      const mediaRecorder = new MediaRecorder(stream,{mimeType: "audio/webm"});
      mediaRecorderRef.current = mediaRecorder;
      audioChunksRef.current = [];

      mediaRecorder.ondataavailable = (e) => {
        if(e.data.size > 0){
           audioChunksRef.current.push(e.data);
        }
       
      };

      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: "audio/webm" });
        //setIsRecording(false);
        console.log("Recorded audio:",audioBlob);
        sendToBackend(audioBlob);
      };

      mediaRecorder.start();
      setIsRecording(true);
      console.log("Recording started...");
    } catch (error) {
      console.error("Microph error:",error);
      alert("Microph access blocked.please allow it in browser settings");
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
      console.log("Recording stopped...");
    }
  };

  // const handleFileUpload = async (e) => {
  //   const file = e.target.files[0];
  //   if (file) {
  //     sendToBackend(file);
  //   }
  // };

  const handleFileUpload = (e) => {
  const file = e.target.files[0];
  if (!file) return;

  // Create preview URL
  const url = URL.createObjectURL(file);
  setPreviewURL(url);

  // Detect file type
  if (file.type.startsWith("video")) {
    setFileType("video");
  } else if (file.type.startsWith("audio")) {
    setFileType("audio");
  }

  // Send file to backend
  sendToBackend(file);
};

const handleAnimationEnd = () => {
  setCurrentIndex((prevIndex) => {
    const nextIndex = prevIndex + 1;

    if (nextIndex < animationQueue.length) {
      setCurrentAction(animationQueue[nextIndex]);
      return nextIndex;
    } else {
      setCurrentAction(null);
      return prevIndex;
    }
  });
};

// const handleAnimationEnd = () => {
//   const nextIndex = currentIndex + 1;

//   if (nextIndex < animationQueue.length) {
//     setCurrentIndex(nextIndex);
//     setCurrentAction(animationQueue[nextIndex]);
//   } else {
//     setCurrentAction(null); // sentence finished
//   }
// };


  const toggleTheme = () => {
    setTheme(theme === "dark" ? "light" : "dark");
  };

  const handleModeChange = (selectedMode) => setMode(selectedMode);
  const handlePlay = () => {
  if (animationQueue.length > 0) {
    setCurrentIndex(0);
    setCurrentAction(animationQueue[0]);
    setReplayTrigger((prev) => prev + 1);
    setIsPaused(false);
  }
};

const handlePause = () => {
  setIsPaused((prev) => !prev); // 🔁 toggle
};

  // Reusable header with navigation and theme toggle
//   const Header = () => (
//     <header className="system-header">
//       <h2 className="system-logo">Mudrika</h2>
//       <nav className="system-nav">
//   <span onClick={() => setPage("home")}>Home</span>
//   <span onClick={() => setPage("system")}>System</span>
//   <span onClick={() => setPage("about")}>About</span>
//   <span onClick={() => setPage("contact")}>Contact</span>
// </nav>


//       <div className="theme-toggle">
//         <label className="switch">
//           <input
//             type="checkbox"
//             checked={theme === "light"}
//             onChange={toggleTheme}
//           />
//           <span className="slider"></span>
//         </label>
//         <p>{theme === "light" ? " Light" : " Dark"}</p>
//       </div>
//     </header>
//   );

const Header = () => (
  <header className="system-header">
    <div className="header-left">
      <h2 className="system-logo">Mudrika</h2>
    </div>

    <nav className="system-nav">
      <span onClick={() => setPage("home")}>Home</span>
      <span onClick={() => setPage("system")}>System</span>
      <span onClick={() => setPage("about")}>About</span>
      <span onClick={() => setPage("contact")}>Contact</span>
    </nav>

    <div className="header-right theme-toggle">
      <label className="switch">
        <input
          type="checkbox"
          checked={theme === "light"}
          onChange={toggleTheme}
        />
        <span className="slider"></span>
      </label>
      <p>{theme === "light" ? "Light" : "Dark"}</p>
    </div>
  </header>
);


if (page === "splash") {
  return (
    <div className="cinematic-splash">
      <div className="cinematic-bg"></div>

      <h1 className="cinematic-title">
        <span>M</span>
        <span>U</span>
        <span>D</span>
        <span>R</span>
        <span>I</span>
        <span>K</span>
        <span>A</span>
      </h1>
    </div>
  );
}


  // 🏠 Home Page
  if (page === "home") {
    return (
      <div className={`app ${theme}`}>
        <div className="home-container">
          <div className="home-left">
            <h1 className="home-title">MUDRIKA</h1>
            <p className="home-subtitle">
              A Speech To Sign Language
              <br /> Translator With Emotion Depiction
            </p>
            <button className="home-button" onClick={() => setPage("system")}>
              Get Started
            </button>
          </div>
          <div className="home-right">
  <div className="home-avatar-3d">
    <Avatar3D
      currentAction="hello"
      currentEmotion={null}
      onAnimationEnd={() => {}}
    />
  </div>
</div>
        </div>
      </div>
    );
  }

  // 💻 System Page
  if (page === "system") {
    return (
      <div className={`app ${theme}`}>
        <Header />
        <div className="system-content">
          <div className="system-left">
            <h3>Input</h3>
            <label htmlFor="mode">Mode</label>
            <select
              id="mode"
              className="mode-dropdown"
              value={mode}
              onChange={(e) => handleModeChange(e.target.value)}
            >
              <option value="">--Select Mode--</option>
              <option value="Mic">Mic</option>
              <option value="System Voice">System Voice</option>
            </select>

            {mode === "Mic" && (
              <div>
                {!isRecording ? (
                  <button className="control-btn" onClick={startRecording}>
                    Start Recording
                  </button>
                ) : (
                  <button className="control-btn" onClick={stopRecording}>
                    Stop Recording
                  </button>
                )}
              </div>
            )}

            {mode === "System Voice" && (
              <div className="file-upload">
                <input
                  type="file"
                  accept="audio/*,video/*"
                  onChange={handleFileUpload}
                />

                {/* SMALL VIDEO PREVIEW FRAME */}
                {previewURL && fileType === "video" && (
                  <div className="system-video-frame">
                    <video src={previewURL} controls />
                 </div>
                )}

                {/* AUDIO PREVIEW */}
                {previewURL && fileType === "audio" && (
                  <div className="system-audio-frame">
                    <audio src={previewURL} controls />
                  </div>
                )}
              </div>
            )}

            <div className="system-controls">
  <button className="control-btn" onClick={handlePlay}>
    Play
  </button>

  <button className="control-btn" onClick={handlePause}>
  {isPaused ? "Resume" : "Pause"}
</button>
</div>

            {isProcessing && (
              <p style={{ color: "#4ed1c5", marginTop: "10px" }}>
                Processing... Please wait 
              </p>
            )}
          </div>

          <div className="system-right">
            {/* <img
              src="/avatar.png"
              alt="Avatar"
              className="system-avatar"
              style={{
                filter: isProcessing ? "grayscale(100%)" : "none",
                opacity: isProcessing ? 0.6 : 1,
              }}
            /> */}

            <div className="avatar-3d-wrapper">
              <Avatar3D
  currentAction={currentAction}
  currentEmotion={currentEmotion}
  replayTrigger={replayTrigger}
  isPaused={isPaused}
  onAnimationEnd={handleAnimationEnd}
/>
            </div>

            <p style={{ color: "#4ed1c5", fontSize: "18px" }}>
              {currentAction
                ? `Avatar signing: ${currentAction}`
                : "No input yet"}
            </p>
          </div>
        </div>
      </div>
    );
  }

  // ℹ️ About Page
  if (page === "about") {
    return (
      <div className={`app ${theme}`}>
        <Header />
        <div className="info-page">
          {/* <h1>About Mudrika</h1> */}
          <h1>
  <span className="highlight">About</span> Us
</h1>

          <p>
            Mudrika is an innovative project designed to bridge the communication
            gap between the hearing-impaired community and the general
            population. It converts speech into sign language using
            advanced NLP and animation technologies.
          </p>
          <p>
            Our goal is to create an inclusive world where communication barriers
            are reduced through technology and compassion.
          </p>
        </div>
      </div>
    );
  }

  // 📞 Contact Page
  if (page === "contact") {
    return (
      <div className={`app ${theme}`}>
        <Header />
        <div className="info-page">
          {/* <h1>Contact Us</h1> */}
          <h1>
  <span className="highlight">Contact</span> Us
</h1>

          <p>
            Have questions, feedback, or collaboration ideas? Reach out to us!
          </p>
          <ul>
            <li> Email: <a href="mailto:team.mudrika@gmail.com">team.mudrika@gmail.com</a></li>
            <li> Phone: +91 9479638889</li>
            <li> University: Banasthali Vidyapith</li>
          </ul>
          <p>We’d love to hear from you 💙</p>
        </div>
      </div>
    );
  }
}

export default App;