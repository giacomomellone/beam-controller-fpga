`default_nettype none
module raster (
    input logic clk, reset, valid, start, last,
    input logic [7:0] pixel,
    output logic finish, complete,
    output logic [19:0] intensity,
    output logic [25:0] moment
);
  logic active;
  logic [11:0] index_q;
  logic [19:0] sum_q;
  logic [25:0] moment_q;
  wire [11:0] index_now = start ? 12'd0 : index_q;
  wire final_pixel = &index_now;
  wire accept = valid && (start || active);
  assign finish = accept && (last || final_pixel);
  assign complete = finish && last && final_pixel;
  assign intensity = (start ? 20'd0 : sum_q) + {12'd0, pixel};
  assign moment = (start ? 26'd0 : moment_q) + index_now[5:0] * pixel;

  always_ff @(posedge clk) begin
    if (reset) begin
      active <= 0;
      index_q <= 0;
      sum_q <= 0;
      moment_q <= 0;
    end else if (accept) begin
      active <= !finish;
      index_q <= index_now + 12'd1;
      sum_q <= intensity;
      moment_q <= moment;
    end
  end
endmodule
`default_nettype wire
