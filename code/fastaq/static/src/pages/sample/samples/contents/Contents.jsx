import React from "react";
// MUI
import Box from "@mui/material/Box";
import Grid from "@mui/material/Grid";
import IconButton from "@mui/material/IconButton";
import Link from "@mui/material/Link";
import Paper from "@mui/material/Paper";
import Stack from "@mui/material/Stack";
import Table from "@mui/material/Table";
import TableBody from "@mui/material/TableBody";
import TableCell from "@mui/material/TableCell";
import TableContainer from "@mui/material/TableContainer";
import TableHead from "@mui/material/TableHead";
import TableRow from "@mui/material/TableRow";
import Typography from "@mui/material/Typography";
// Icons
import AddIcon from "@mui/icons-material/Add";
import DarkModeIcon from "@mui/icons-material/DarkMode";
import DeleteIcon from "@mui/icons-material/Delete";
import LightModeIcon from "@mui/icons-material/LightMode";
// Theme
import CustomTheme from "@app/themes/CustomTheme";
// Dialogs
import StoreDialog from "@app/pages/sample/samples/dialogs/StoreDialog";
import UpdateDialog from "@app/pages/sample/samples/dialogs/UpdateDialog";
import DeleteDialog from "@app/pages/sample/samples/dialogs/DeleteDialog";

const Contents = ({ state }) => {
  // テーマ読み込み
  const customTheme = CustomTheme(state.mode);

  return (
    <React.Fragment>
      <Grid
        container
        spacing={0}
        direction='column'
        alignItems='center'
        sx={{
          minHeight: "100vh",
          bgcolor: "background.default",
          px: 2,
          py: 4,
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

          <IconButton onClick={state.toggleStoreDialog} aria-label='add sample'>
            {<AddIcon />}
          </IconButton>
        </Stack>

        <Grid item xs={12} sx={{ width: "100%", maxWidth: 1080 }}>
          <Typography variant='h5' sx={{ fontWeight: 400, mb: 3 }}>
            {"サンプルデータ一覧"}
          </Typography>

          <TableContainer component={Paper} variant='outlined'>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>{"ID"}</TableCell>
                  <TableCell>{"内容"}</TableCell>
                  <TableCell>{"作成日"}</TableCell>
                  <TableCell align='right'>{"操作"}</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {state.samples.length == 0 && (
                  <TableRow>
                    <TableCell colSpan={4}>
                      <Box
                        sx={{
                          display: "flex",
                          alignItems: "center",
                          justifyContent: "center",
                          minHeight: 200
                        }}
                      >
                        <Typography color='text.secondary'>{"データが存在しません。"}</Typography>
                      </Box>
                    </TableCell>
                  </TableRow>
                )}
                {state.samples.map((sample) => (
                  <TableRow key={sample.id}>
                    <TableCell>{sample.id}</TableCell>
                    <TableCell>
                      <Link
                        component='button'
                        onClick={() => state.toggleUpdateDialog(sample)}
                      >
                        {sample.content}
                      </Link>
                    </TableCell>
                    <TableCell>{sample.created_at}</TableCell>
                    <TableCell align='right'>
                      <IconButton
                        onClick={() => state.toggleDeleteDialog(sample)}
                        aria-label='delete sample'
                        size='small'
                      >
                        {<DeleteIcon fontSize='small' />}
                      </IconButton>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </Grid>
      </Grid>

      <StoreDialog state={state} />
      <UpdateDialog state={state} />
      <DeleteDialog state={state} />
    </React.Fragment>
  );
};

export default Contents;
