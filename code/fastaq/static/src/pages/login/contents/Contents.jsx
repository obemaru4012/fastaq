import React from "react";
// MUI
import Alert from "@mui/material/Alert";
import Box from "@mui/material/Box";
import Button from "@mui/material/Button";
import Grid from "@mui/material/Grid";
import IconButton from "@mui/material/IconButton";
import InputAdornment from "@mui/material/InputAdornment";
import Stack from "@mui/material/Stack";
import TextField from "@mui/material/TextField";
import { useMediaQuery } from "@mui/material";
import DarkModeIcon from "@mui/icons-material/DarkMode";
import LightModeIcon from "@mui/icons-material/LightMode";
// Icons
import EmailIcon from "@mui/icons-material/Email";
import LockIcon from "@mui/icons-material/Lock";
import LoginIcon from "@mui/icons-material/Login";
// Theme
import CustomTheme from "@app/themes/CustomTheme";
// Logo
import logoUrl from "@img/logo.svg";

const Contents = ({ state, error }) => {
  // テーマ読み込み
  const customTheme = CustomTheme(state.mode);
  // 画面幅が "lg"（1280px以上）なら true、それ未満なら false
  const isLargeUp = useMediaQuery(customTheme.breakpoints.up("lg"));
  // 画面幅が "md"（800px以上）なら true、それ未満なら false
  const isMediumUp = useMediaQuery(customTheme.breakpoints.up("md"));
  // 画面判定
  const isLarge = isLargeUp;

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
        <IconButton
          onClick={state.toggleMode}
          aria-label='toggle dark mode'
          sx={{ position: "absolute", top: 16, right: 16 }}
        >
          {state.mode === "dark" ? <LightModeIcon /> : <DarkModeIcon />}
        </IconButton>

        <Grid item xs={12}>
          <Box
            sx={{
              width: isMediumUp ? 800 : 320,
              textAlign: "center"
            }}
          >
            <Stack
              gap={4}
              direction={isMediumUp ? "row" : "column"}
              alignItems={"center"}
              justifyContent={"center"}
              sx={{ width: "100%" }}
            >
              <Box
                component='img'
                src={logoUrl}
                alt='fastaq logo'
                sx={{
                  width: isMediumUp ? 180 : 140,
                  height: isMediumUp ? 180 : 140
                }}
              />
              <Stack gap={2} alignItems={"center"} sx={{ width: "100%" }}>
                {error && (
                  <Alert severity='error' sx={{ width: "100%" }}>
                    {error}
                  </Alert>
                )}
                <Box
                  component='form'
                  onSubmit={(event) => {
                    event.preventDefault();
                    state.login();
                  }}
                  sx={{ width: "100%" }}
                >
                  <Stack gap={2}>
                    <TextField
                      {...state.form.email}
                      InputProps={{
                        startAdornment: (
                          <InputAdornment position='start'>
                            <EmailIcon />
                          </InputAdornment>
                        )
                      }}
                      sx={{ width: "100%" }}
                    />
                    <TextField
                      {...state.form.password}
                      InputProps={{
                        startAdornment: (
                          <InputAdornment position='start'>
                            <LockIcon />
                          </InputAdornment>
                        )
                      }}
                      sx={{ width: "100%" }}
                    />
                    <Button
                      type='submit'
                      variant='outlined'
                      size='large'
                      startIcon={<LoginIcon />}
                      sx={{ paddingY: 1, width: "100%" }}
                    >
                      {"ログイン"}
                    </Button>
                  </Stack>
                </Box>
              </Stack>
            </Stack>
          </Box>
        </Grid>
      </Grid>
    </React.Fragment>
  );
};

export default Contents;
