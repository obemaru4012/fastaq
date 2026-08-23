import { useEffect, useTransition, useState } from "react";
import { generateForm } from "@app/commons/formGenerator";

const COLOR_MODE_KEY = "color-mode";

const getInitialMode = () => {
  const saved = window.localStorage.getItem(COLOR_MODE_KEY);
  if (saved === "light" || saved === "dark") return saved;
  return window.matchMedia("(prefers-color-scheme: dark)").matches
    ? "dark"
    : "light";
};

/**
 * Hooks
 */
const usePageState = ({ props }) => {
  const [mode, setMode] = useState(getInitialMode);
  const [email, setEmail] = useState(props.responses.email || "");
  const [password, setPassword] = useState("");

  const login = () => {
    const form = generateForm({
      path: "/login",
      data: {
        email: email,
        password: password,
        csrf_token: props.responses.csrf_token
      }
    });
    form.submit();
  };

  useEffect(() => {
    window.localStorage.setItem(COLOR_MODE_KEY, mode);
  }, [mode]);

  const toggleMode = () => {
    setMode((prev) => (prev === "light" ? "dark" : "light"));
  };

  return {
    mode,
    toggleMode,
    form: {
      email: {
        id: "email",
        name: "email",
        label: "メールアドレス",
        placeholder: "on.kato@protonmail.com",
        required: true,
        value: email,
        onChange: (event) => {
          setEmail(event.target.value);
        }
      },
      password: {
        id: "password",
        name: "password",
        label: "パスワード",
        placeholder: "****************",
        required: true,
        type: "password",
        value: password,
        onChange: (event) => {
          setPassword(event.target.value);
        }
      }
    },

    login
  };
};

export default usePageState;
