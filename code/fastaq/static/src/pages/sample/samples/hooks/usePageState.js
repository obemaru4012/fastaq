import { useEffect, useTransition, useState } from "react";
import axios from "axios";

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
  const [samples, setSamples] = useState(props.responses.samples);
  const csrfToken = props.responses.csrf_token;

  const [isPending, startTransition] = useTransition();

  useEffect(() => {
    window.localStorage.setItem(COLOR_MODE_KEY, mode);
  }, [mode]);

  const toggleMode = () => {
    setMode((prev) => (prev === "light" ? "dark" : "light"));
  };

  const [content, setContent] = useState("");
  const [selectedSample, setSelectedSample] = useState(null);

  const [isStoreDialog, setIsStoreDialog] = useState(false);
  const toggleStoreDialog = (event) => {
    setContent("");
    setIsStoreDialog(!isStoreDialog);
  };

  const [isUpdateDialog, setIsUpdateDialog] = useState(false);
  const toggleUpdateDialog = (sample) => {
    if (!isUpdateDialog) {
      setSelectedSample(sample);
      setContent(sample.content);
    }
    setIsUpdateDialog(!isUpdateDialog);
  };

  const [isDeleteDialog, setIsDeleteDialog] = useState(false);
  const toggleDeleteDialog = (sample) => {
    if (!isDeleteDialog) {
      setSelectedSample(sample);
    }
    setIsDeleteDialog(!isDeleteDialog);
  };

  const store = () => {
    startTransition(async () => {
      const res = await axios.post(
        "/samples/store",
        { content },
        { headers: { "X-CSRF-Token": csrfToken } }
      );
      setSamples((prev) => [...prev, res.data.sample]);
      setIsStoreDialog(false);
    });
  };

  const update = () => {
    startTransition(async () => {
      const res = await axios.post(
        `/samples/${selectedSample.id}/update`,
        { content },
        { headers: { "X-CSRF-Token": csrfToken } }
      );
      setSamples((prev) =>
        prev.map((sample) => (sample.id === res.data.sample.id ? res.data.sample : sample))
      );
      setIsUpdateDialog(false);
    });
  };

  const remove = () => {
    startTransition(async () => {
      await axios.post(
        `/samples/${selectedSample.id}/delete`,
        {},
        { headers: { "X-CSRF-Token": csrfToken } }
      );
      setSamples((prev) => prev.filter((sample) => sample.id !== selectedSample.id));
      setIsDeleteDialog(false);
    });
  };

  return {
    mode,
    toggleMode,
    samples,
    selectedSample,
    isPending,
    form: {
      content: {
        id: "content",
        name: "content",
        label: "内容",
        required: true,
        value: content,
        onChange: (event) => {
          setContent(event.target.value);
        }
      }
    },
    isStoreDialog,
    toggleStoreDialog,
    isUpdateDialog,
    toggleUpdateDialog,
    isDeleteDialog,
    toggleDeleteDialog,
    store,
    update,
    remove
  };
};

export default usePageState;
