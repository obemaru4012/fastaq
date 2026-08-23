import React from "react";
// MUI
import Box from "@mui/material/Box";
import Button from "@mui/material/Button";
import Chip from "@mui/material/Chip";
import Divider from "@mui/material/Divider";
import Grid from "@mui/material/Grid";
import IconButton from "@mui/material/IconButton";
import Stack from "@mui/material/Stack";
import Typography from "@mui/material/Typography";
import { useMediaQuery } from "@mui/material";
// Icons
import DarkModeIcon from "@mui/icons-material/DarkMode";
import GitHubIcon from "@mui/icons-material/GitHub";
import LightModeIcon from "@mui/icons-material/LightMode";
import LoginIcon from "@mui/icons-material/Login";
import LogoutIcon from "@mui/icons-material/Logout";
import SaveIcon from "@mui/icons-material/Save";
// Theme
import CustomTheme from "@app/themes/CustomTheme";
// Logo
import logoUrl from "@img/logo.svg";

const TECH_STACK = ["React 19", "MUI v7", "Vite 8", "Emotion"];

const Contents = ({ state }) => {
  // テーマ読み込み
  const customTheme = CustomTheme(state.mode);
  // 画面幅が "lg"（1280px以上）なら true、それ未満なら false
  const isLargeUp = useMediaQuery(customTheme.breakpoints.up("lg"));
  // 画面幅が "md"（800px以上）なら true、それ未満なら false
  const isMediumUp = useMediaQuery(customTheme.breakpoints.up("md"));
  // 画面判定
  const isLarge = isLargeUp;
  const isMedium = !isLargeUp && isMediumUp;

  return (
    <React.Fragment>
      <Grid
        container
        spacing={0}
        direction='column'
        alignItems='center'
        justifyContent='center'
        sx={{
          minHeight: "100vh",
          bgcolor: "background.default",
          px: 2,
          position: "relative"
        }}
      >
        <Stack
          direction='row'
          spacing={1}
          sx={{ position: "fixed", top: 16, right: 16 }}
        >
          <IconButton onClick={state.toggleMode} aria-label='toggle dark mode'>
            {state.mode === "dark" ? <LightModeIcon /> : <DarkModeIcon />}
          </IconButton>

          {!state.isAuthenticated && (
            <IconButton href={"/login"} aria-label='logint'>
              {<LoginIcon />}
            </IconButton>
          )}

          {state.isAuthenticated && (
            <IconButton href={"/logout"} aria-label='logout'>
              {<LogoutIcon />}
            </IconButton>
          )}
        </Stack>

        <Grid item xs={12}>
          <Box
            sx={{
              maxWidth: 640,
              textAlign: "center"
            }}
          >
            <Box
              component='img'
              src={logoUrl}
              alt='fastaq logo'
              sx={{
                width: isLarge ? 180 : 88,
                height: isLarge ? 180 : 88,
                mb: 2
              }}
            />

            <Typography
              variant={isLarge ? "h2" : isMedium ? "h3" : "h4"}
              component='h1'
              sx={{ fontWeight: 700, color: "text.primary" }}
            >
              {"FaStaq"}
            </Typography>

            <Typography
              variant='body1'
              sx={{ mt: 2, mb: 4, color: "text.secondary" }}
            >
              {
                "A FastAPI boilerplate — Jinja2-rendered views, embedded initial props, and Vite-built React components."
              }
            </Typography>

            <Stack
              direction='row'
              spacing={1}
              justifyContent='center'
              flexWrap='wrap'
              useFlexGap
              sx={{ mb: 4 }}
            >
              {TECH_STACK.map((tech) => (
                <Chip key={tech} label={tech} variant='outlined' />
              ))}
            </Stack>

            <Divider sx={{ mb: 4 }} />

            <Stack direction='row' gap={2} justifyContent='center'>
              <Button
                variant='outlined'
                size='large'
                href='https://github.com/obemaru4012/fastaq'
                target='_blank'
                rel='noopener noreferrer'
                startIcon={<GitHubIcon />}
              >
                {"GitHubを見る"}
              </Button>
              {state.isAuthenticated && (
                <Button
                  variant='contained'
                  size='large'
                  href='/samples'
                  startIcon={<SaveIcon />}
                >
                  {"サンプルデータ登録"}
                </Button>
              )}
            </Stack>
          </Box>
        </Grid>
      </Grid>
    </React.Fragment>
  );
};

export default Contents;
