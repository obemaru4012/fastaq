import React from "react";
// MUI
import Box from "@mui/material/Box";
import Button from "@mui/material/Button";
import IconButton from "@mui/material/IconButton";
import Typography from "@mui/material/Typography";
// Icons
import DarkModeIcon from "@mui/icons-material/DarkMode";
import HomeIcon from "@mui/icons-material/Home";
import LightModeIcon from "@mui/icons-material/LightMode";

const Content = ({ state }) => {
  return (
    <Box
      sx={{
        minHeight: "100vh",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        bgcolor: "background.default",
        px: 2,
        position: "relative"
      }}
    >
      <IconButton
        onClick={state.toggleMode}
        aria-label='toggle dark mode'
        sx={{ position: "fixed", top: 16, right: 16 }}
      >
        {state.mode === "dark" ? <LightModeIcon /> : <DarkModeIcon />}
      </IconButton>

      <Typography
        component='h1'
        sx={{ fontWeight: 700, fontSize: { xs: "4rem", md: "6rem" } }}
      >
        {state.statusCode}
      </Typography>
      <Typography variant='h6' color='text.secondary' sx={{ mb: 4 }}>
        {state.message}
      </Typography>
      <Button variant='outlined' size='large' startIcon={<HomeIcon />} href='/'>
        {"トップへ戻る"}
      </Button>
    </Box>
  );
};

export default Content;
