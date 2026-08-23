import React from "react";
import { createRoot } from "react-dom/client";
// MUI5
import Backdrop from "@mui/material/Backdrop";
import CircularProgress from "@mui/material/CircularProgress";
import CssBaseline from "@mui/material/CssBaseline";
import Container from "@mui/material/Container";
import { ThemeProvider } from "@mui/material/styles";
import { useMediaQuery } from "@mui/material";
// Hooks
import usePageState from "@app/pages/sample/samples/hooks/usePageState";
// Theme
import CustomTheme from "@app/themes/CustomTheme";
// Contents
import Contents from "@app/pages/sample/samples/contents/Contents";

const Samples = () => {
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

  // 画面幅が "md"（800px以上）なら true、それ未満なら false
  const isMediumUp = useMediaQuery(customTheme.breakpoints.up("md"));

  return (
    <React.Fragment>
      <ThemeProvider theme={customTheme}>
        <CssBaseline />
        <Container maxWidth={false} disableGutters={true}>
          <Contents state={state} error={props.responses.error} />
        </Container>
      </ThemeProvider>
    </React.Fragment>
  );
};

if (document.getElementById("root")) {
  const root = createRoot(document.getElementById("root"));
  root.render(<Samples />);
}
