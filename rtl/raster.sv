`default_nettype none
module raster (
    input logic clk, reset, valid, start, last,
    input logic [7:0] pixel,
    output logic finish, complete,
    output logic [19:0] intensity,
    output logic [25:0] moment
);
  localparam int ColumnBits = 6;
  localparam int IndexBits = 2 * ColumnBits;
  localparam logic [IndexBits-1:0] LastIndex = '1;

  logic active;
  logic [IndexBits-1:0] next_index;
  logic [19:0] intensity_q;
  logic [25:0] moment_q;

  wire accept = valid && (start || active);
  wire [IndexBits-1:0] index_now = start ? '0 : next_index;
  wire [ColumnBits-1:0] column = index_now[ColumnBits-1:0];
  wire final_pixel = index_now == LastIndex;

  // Present the current byte in the sums on the same edge as finish.
  assign finish = accept && (last || final_pixel);
  assign complete = finish && last && final_pixel;
  assign intensity = (start ? '0 : intensity_q) + 20'(pixel);
  assign moment = (start ? '0 : moment_q) + column * pixel;

  always_ff @(posedge clk) begin
    if (reset) begin
      active <= 1'b0;
      next_index <= '0;
      intensity_q <= '0;
      moment_q <= '0;
    end else if (accept) begin
      active <= !finish;
      next_index <= index_now + 1'b1;
      intensity_q <= intensity;
      moment_q <= moment;
    end
  end
endmodule
`default_nettype wire
