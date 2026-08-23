import React from "react";
import { createRoot } from "react-dom/client";
// MUI5
import CssBaseline from "@mui/material/CssBaseline";
import Container from "@mui/material/Container";
import { ThemeProvider } from "@mui/material/styles";
// Hooks
import usePageState from "@app/pages/error/hooks/usePageState";
// Theme
import CustomTheme from "@app/themes/CustomTheme";
// Contents
import Content from "@app/pages/error/contents/Content";

const ErrorPage = () => {
  const propsContainer = document.getElementById("root");
  const rawProps = Object.assign({}, propsContainer.dataset);

  const props = {
    ...rawProps,
    responses: rawProps.responses ? JSON.parse(rawProps.responses) : {}
  };

  // Hooks
  const state = usePageState({ props: props });

  // テーマ読み込み
  const customTheme = CustomTheme(state.mode);

  return (
    <React.Fragment>
      <ThemeProvider theme={customTheme}>
        <CssBaseline />
        <Container maxWidth={false} disableGutters={true}>
          <Content state={state} />
        </Container>
      </ThemeProvider>
    </React.Fragment>
  );
};

if (document.getElementById("root")) {
  const root = createRoot(document.getElementById("root"));
  root.render(<ErrorPage />);
}
