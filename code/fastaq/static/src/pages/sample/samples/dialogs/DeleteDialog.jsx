import React from "react";
import Button from "@mui/material/Button";
import Dialog from "@mui/material/Dialog";
import DialogActions from "@mui/material/DialogActions";
import DialogContent from "@mui/material/DialogContent";
import DialogContentText from "@mui/material/DialogContentText";
import DialogTitle from "@mui/material/DialogTitle";
import Divider from "@mui/material/Divider";

const DeleteDialog = ({ state }) => {
  return (
    <Dialog
      open={state.isDeleteDialog}
      onClose={state.toggleDeleteDialog}
      fullWidth
      maxWidth='md'
    >
      <DialogTitle>{"サンプルを削除"}</DialogTitle>
      <DialogContent>
        <DialogContentText>
          {`「${state.selectedSample ? state.selectedSample.content : ""}」を削除します。よろしいですか？`}
        </DialogContentText>
      </DialogContent>

      <Divider />

      <DialogActions>
        <Button
          size={"large"}
          variant={"outlined"}
          onClick={state.toggleDeleteDialog}
        >
          {"キャンセル"}
        </Button>
        <Button
          size={"large"}
          color={"error"}
          variant={"contained"}
          onClick={state.remove}
          disabled={state.isPending}
        >
          {"削除"}
        </Button>
      </DialogActions>
    </Dialog>
  );
};

export default DeleteDialog;
