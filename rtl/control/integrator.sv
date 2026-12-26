`default_nettype none
module integrator (
    input logic clk, reset, done, good,
    input logic [13:0] x,
    output logic signed [15:0] command,
    output logic fault
);
  // Signed Q8 pixel-equivalent correction. Positive pitch decreases x.
  localparam logic signed [16:0] Center = 17'sd8064;
  localparam logic signed [16:0] Limit = 17'sd2048;
  wire signed [16:0] error_px = $signed({3'b000, x}) - Center;
  wire signed [16:0] candidate = $signed({command[15], command}) + (error_px >>> 1);

  always_ff @(posedge clk) begin
    if (reset) begin
      command <= 0;
      fault <= 0;
    end else if (done) begin
      fault <= !good;
      if (good) begin
        if (candidate > Limit) command <= 16'sd2048;
        else if (candidate < -Limit) command <= -16'sd2048;
        else command <= candidate[15:0];
      end
    end
  end
endmodule
`default_nettype wire
